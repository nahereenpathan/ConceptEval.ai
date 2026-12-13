import json

from app.models.enums import Language
from app.models.responses import ASTFindings

RESPONSE_SCHEMA_HINT = """
Respond with ONLY a single JSON object (no markdown fences, no prose) matching exactly this shape:

{
  "correctness": {
    "is_functionally_correct": bool,
    "passes_stated_goal": bool,
    "reasoning": string,
    "edge_cases_missed": [string, ...]
  },
  "constraint_violations": [
    {
      "constraint": string,
      "violated": bool,
      "severity": "critical" | "major" | "minor" | null,
      "explanation": string,
      "line_reference": int | null
    }
  ],
  "complexity_analysis": {
    "detected_time_complexity": string | null,
    "expected_time_complexity": string | null,
    "exceeds_expected": bool
  },
  "intent_alignment_score": int (0-100),
  "summary": string,
  "optimized_code": {
    "code": string,
    "explanation_of_changes": string,
    "still_respects_constraints": bool
  } | null
}
""".strip()


def build_review_prompt(
    problem_statement: str,
    source_code: str,
    language: Language,
    ast_findings: ASTFindings,
) -> str:
    """
    The AST findings are handed to the LLM as ground truth so it isn't guessing
    whether recursion/loops exist - it only has to reason about whether that
    matches the stated intent, and about correctness/complexity/scoring.
    """
    ast_facts_json = json.dumps(ast_findings.model_dump(), indent=2)

    return f"""You are a rigorous code reviewer checking whether submitted code fulfills a stated
problem statement (functional goals + constraints).

Static analysis has already extracted these ground-truth facts from the code via tree-sitter -
treat them as authoritative, do not contradict them:
{ast_facts_json}

## Problem statement
{problem_statement}

## Submitted code ({language.value})
```{language.value}
{source_code}
```

## Your task
1. Judge functional correctness against the problem statement.
2. Check every explicit constraint in the problem statement (e.g. "use loops not recursion",
   "O(n) time", "no built-in sort") against both the code and the static analysis facts above.
3. Estimate time complexity and compare it to what the problem statement implies or states.
4. Produce an intent_alignment_score (0-100): 100 means the code fully satisfies both the
   functional goal AND every constraint; deduct heavily for constraint violations even if the
   output is technically correct.
5. Provide an optimized_code version that fixes any violations/inefficiencies while preserving
   the original language and the problem's constraints.

{RESPONSE_SCHEMA_HINT}"""
