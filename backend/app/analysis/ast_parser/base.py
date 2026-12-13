from abc import ABC, abstractmethod

from app.models.responses import ASTFindings


class BaseASTParser(ABC):
    """
    Every language parser must implement `analyze` and return deterministic
    facts about the code - never opinions. Opinions belong to the LLM layer.
    """

    @abstractmethod
    def analyze(self, source_code: str) -> ASTFindings:
        raise NotImplementedError

    def _safe_notes(self, notes: list[str]) -> list[str]:
        # keep notes short - they get embedded directly into the LLM prompt
        return [n.strip() for n in notes if n.strip()][:10]
