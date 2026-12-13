import json
import logging

from app.core.config import Settings

logger = logging.getLogger(__name__)


class LLMClientError(Exception):
    """Raised when the LLM call fails or returns unparsable content."""


class LLMClient:
    """
    Calls the configured LLM provider and returns raw JSON text.
    Validation into the ReviewReport model happens one layer up, in the
    orchestrator - this class's only job is "get a JSON string back".
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def get_structured_review(self, prompt: str) -> dict:
        if self._settings.llm_provider == "anthropic":
            raw_text = await self._call_anthropic(prompt)
        elif self._settings.llm_provider == "openai":
            raw_text = await self._call_openai(prompt)
        elif self._settings.llm_provider == "gemini":
            raw_text = await self._call_gemini(prompt)
        else:
            raise LLMClientError(f"Unknown LLM_PROVIDER: {self._settings.llm_provider}")

        return self._parse_json(raw_text)

    async def _call_anthropic(self, prompt: str) -> str:
        from anthropic import AsyncAnthropic

        client = AsyncAnthropic(api_key=self._settings.anthropic_api_key)
        response = await client.messages.create(
            model=self._settings.anthropic_model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    async def _call_openai(self, prompt: str) -> str:
        from openai import AsyncOpenAI

        client = AsyncOpenAI(api_key=self._settings.openai_api_key)
        response = await client.chat.completions.create(
            model=self._settings.openai_model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
        )
        return response.choices[0].message.content or ""

    async def _call_gemini(self, prompt: str) -> str:
        import httpx

        if not self._settings.gemini_api_key:
            raise LLMClientError("GEMINI_API_KEY is not set")

        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self._settings.gemini_model}:generateContent"
        )
        payload = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "maxOutputTokens": 8192},
        }
        try:
            async with httpx.AsyncClient(timeout=120) as client:
                response = await client.post(
                    url, json=payload, headers={"x-goog-api-key": self._settings.gemini_api_key}
                )
        except httpx.HTTPError as exc:
            raise LLMClientError(f"Gemini request failed: {exc}") from exc

        if response.status_code != 200:
            logger.error("Gemini API error %s: %s", response.status_code, response.text[:500])
            raise LLMClientError(f"Gemini API returned {response.status_code}")

        data = response.json()
        candidates = data.get("candidates") or []
        if not candidates:
            raise LLMClientError(f"Gemini returned no candidates: {str(data)[:300]}")
        parts = candidates[0].get("content", {}).get("parts", [])
        return "".join(part.get("text", "") for part in parts if not part.get("thought"))

    def _parse_json(self, raw_text: str) -> dict:
        cleaned = raw_text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as exc:
            logger.error("LLM returned unparsable JSON: %s", cleaned[:500])
            raise LLMClientError("LLM response was not valid JSON") from exc
