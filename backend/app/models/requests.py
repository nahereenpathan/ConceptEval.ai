from pydantic import BaseModel, Field, field_validator

from app.models.enums import Language


class ReviewRequest(BaseModel):
    problem_statement: str = Field(
        ...,
        min_length=10,
        max_length=4000,
        description="Functional goals and constraints, e.g. 'Print Fibonacci terms using loops, O(n) time'",
    )
    source_code: str = Field(..., min_length=1, description="The candidate source code to review")
    language: Language

    @field_validator("source_code")
    @classmethod
    def strip_trailing_whitespace(cls, value: str) -> str:
        return value.rstrip()
