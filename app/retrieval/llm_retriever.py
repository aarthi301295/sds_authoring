import json
import requests

from config import GROQ_API_KEY
from models.response import ChemicalResponse
from utils.logger import get_logger

logger = get_logger(__name__)


class LLMRetriever:

    URL = "https://api.groq.com/openai/v1/chat/completions"

    def enrich(
        self,
        chemical: ChemicalResponse
    ) -> ChemicalResponse:

        if (
            chemical.formula
            and chemical.cas_number
        ):
            return chemical

        payload = self._extract(
            chemical.chemical_name
        )

        chemical.formula = (
            chemical.formula
            or payload.get("formula")
        )

        chemical.weight = (
            chemical.weight
            or payload.get("weight")
        )

        chemical.cas_number = (
            chemical.cas_number
            or payload.get("cas_number")
        )

        return chemical

    def _extract(self, chemical_name: str):

        try:

            prompt = self._load_prompt(
                chemical_name
            )

            response = requests.post(
                self.URL,
                headers={
                    "Authorization":
                    f"Bearer {GROQ_API_KEY}",
                    "Content-Type":
                    "application/json"
                },
                json={
                    "model":
                    "mixtral-8x7b-32768",
                    "temperature": 0,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                },
                timeout=60
            )

            content = (
                response.json()["choices"][0]
                ["message"]["content"]
            )

            return json.loads(content)

        except Exception:

            logger.exception(
                "LLM extraction failed"
            )

            return {}

    @staticmethod
    def _load_prompt(
        chemical_name: str
    ):

        with open(
            "constants/prompts/"
            "chemical_extraction.md",
            encoding="utf-8"
        ) as file:

            prompt = file.read()

        return prompt.replace(
            "{chemical_name}",
            chemical_name
        )