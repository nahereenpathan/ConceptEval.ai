from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

MOCK_LLM_RESPONSE = {
    "correctness": {
        "is_functionally_correct": True,
        "passes_stated_goal": True,
        "reasoning": "The code prints the first n Fibonacci terms correctly.",
        "edge_cases_missed": [],
    },
    "constraint_violations": [
        {
            "constraint": "must use loops, not recursion",
            "violated": False,
            "severity": None,
            "explanation": "Code uses a for loop, no recursive calls detected.",
            "line_reference": None,
        }
    ],
    "complexity_analysis": {
        "detected_time_complexity": "O(n)",
        "expected_time_complexity": "O(n)",
        "exceeds_expected": False,
    },
    "intent_alignment_score": 95,
    "summary": "Correct, efficient, and matches the loop constraint.",
    "optimized_code": None,
}


def test_review_endpoint_returns_valid_report():
    with patch(
        "app.analysis.llm_client.LLMClient.get_structured_review",
        new=AsyncMock(return_value=MOCK_LLM_RESPONSE),
    ):
        response = client.post(
            "/api/review",
            json={
                "problem_statement": "Print the first n Fibonacci terms using loops, in O(n) time.",
                "source_code": "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        print(a)\n        a, b = b, a + b",
                "language": "python",
            },
        )

    assert response.status_code == 200
    body = response.json()
    assert body["intent_alignment_score"] == 95
    assert body["ast_findings"]["uses_loops"] is True
    assert body["ast_findings"]["uses_recursion"] is False


def test_review_endpoint_rejects_short_problem_statement():
    response = client.post(
        "/api/review",
        json={"problem_statement": "short", "source_code": "print(1)", "language": "python"},
    )
    assert response.status_code == 422
