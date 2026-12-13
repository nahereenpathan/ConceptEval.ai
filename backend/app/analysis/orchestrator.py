import logging

from pydantic import ValidationError

from app.analysis.ast_parser import get_parser
from app.analysis.llm_client import LLMClient, LLMClientError
from app.analysis.prompt_builder import build_review_prompt
from app.core.config import Settings
from app.models.requests import ReviewRequest
from app.models.responses import ReviewReport

logger = logging.getLogger(__name__)


class ReviewOrchestrationError(Exception):
    """Raised when the end-to-end review pipeline fails in a way the caller should see as a 502."""


class ReviewOrchestrator:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._llm_client = LLMClient(settings)

    async def run_review(self, request: ReviewRequest) -> ReviewReport:
        parser = get_parser(request.language)
        ast_findings = parser.analyze(request.source_code)

        prompt = build_review_prompt(
            problem_statement=request.problem_statement,
            source_code=request.source_code,
            language=request.language,
            ast_findings=ast_findings,
        )

        try:
            raw_json = await self._llm_client.get_structured_review(prompt)
        except LLMClientError as exc:
            logger.error("LLM call failed: %s", exc)
            raise ReviewOrchestrationError(str(exc)) from exc

        # Attach fields the LLM doesn't need to (re)produce - keeps the prompt
        # schema minimal and avoids the model inventing its own language value.
        raw_json["language"] = request.language.value
        raw_json["ast_findings"] = ast_findings.model_dump()
        if raw_json.get("optimized_code") is not None:
            raw_json["optimized_code"]["language"] = request.language.value

        try:
            report = ReviewReport.model_validate(raw_json)
        except ValidationError as exc:
            logger.error("LLM output failed schema validation: %s", exc)
            raise ReviewOrchestrationError("LLM output did not match the expected schema") from exc

        self._cross_check_ast_claims(report)
        return report

    def _cross_check_ast_claims(self, report: ReviewReport) -> None:
        """
        If the AST says no recursion exists but a violation claims recursion
        was used (or vice versa), log it loudly - this is exactly the kind of
        silent LLM hallucination this architecture is designed to catch.
        """
        if report.ast_findings is None:
            return
        for violation in report.constraint_violations:
            mentions_recursion = "recursion" in violation.constraint.lower()
            if mentions_recursion and violation.violated != report.ast_findings.uses_recursion:
                logger.warning(
                    "Possible LLM/AST mismatch on recursion claim: violation=%s ast=%s",
                    violation.violated,
                    report.ast_findings.uses_recursion,
                )
