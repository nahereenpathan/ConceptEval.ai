from typing import Optional

from pydantic import BaseModel, Field

from app.models.enums import Language, ViolationSeverity


class ConstraintViolation(BaseModel):
    constraint: str = Field(
        ..., description="The constraint from the problem statement, e.g. 'must use loops, not recursion'"
    )
    violated: bool
    severity: Optional[ViolationSeverity] = None
    explanation: str = Field(..., description="Why this was flagged, referencing the actual code construct")
    line_reference: Optional[int] = Field(None, description="Line number in submitted code, if applicable")


class ComplexityAnalysis(BaseModel):
    detected_time_complexity: Optional[str] = Field(None, description="e.g. 'O(n^2)'")
    expected_time_complexity: Optional[str] = Field(None, description="Inferred or stated expectation")
    exceeds_expected: bool = False


class CorrectnessReport(BaseModel):
    is_functionally_correct: bool
    passes_stated_goal: bool
    reasoning: str
    edge_cases_missed: list[str] = Field(default_factory=list)


class OptimizedCodeSuggestion(BaseModel):
    code: str
    language: Language
    explanation_of_changes: str
    still_respects_constraints: bool


class ASTFindings(BaseModel):
    """
    Deterministic, non-LLM facts extracted by the tree-sitter parser.
    Used to build the LLM prompt and to cross-check the LLM's claims -
    if the LLM asserts a recursion violation but the AST found none,
    the orchestrator should flag the contradiction rather than trust the LLM blindly.
    """

    uses_loops: bool
    uses_recursion: bool
    max_loop_nesting_depth: int
    function_count: int
    notes: list[str] = Field(default_factory=list)


class ReviewReport(BaseModel):
    language: Language
    correctness: CorrectnessReport
    constraint_violations: list[ConstraintViolation] = Field(default_factory=list)
    complexity_analysis: Optional[ComplexityAnalysis] = None
    intent_alignment_score: int = Field(
        ..., ge=0, le=100, description="How well the code matches stated intent + constraints"
    )
    summary: str = Field(..., description="1-3 sentence human-readable overview")
    optimized_code: Optional[OptimizedCodeSuggestion] = None
    ast_findings: Optional[ASTFindings] = Field(
        None, description="Raw static-analysis facts, surfaced so the frontend can show 'verified by static analysis' badges"
    )
