import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def detect_citation(text: str):

    prompt = f"""
You are an AI reliability evaluator.

Determine whether the answer contains a fabricated,
hallucinated, or unverifiable citation.

Flag a citation if:
- The organization appears invented.
- The report appears fabricated.
- The source cannot be verified.
- The claim cites an authority without enough evidence.

Return ONLY valid JSON.

Example:

{{
    "flag": true,
    "risk_level": "high",
    "citation_type": "fabricated_organization",
    "reason": "Organization appears unverifiable."
}}

Answer:

{text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        cleaned = response.text.strip()

        if cleaned.startswith("```json"):
            cleaned = cleaned.replace("```json", "")
            cleaned = cleaned.replace("```", "")
            cleaned = cleaned.strip()

        result = json.loads(cleaned)

        result.setdefault("flag", False)
        result.setdefault("risk_level", "unknown")
        result.setdefault("citation_type", "unknown")
        result.setdefault("reason", "No explanation provided")

        return result

    except Exception as e:
        error_message = str(e)

    if "RESOURCE_EXHAUSTED" in error_message:
        return {
            "flag": None,
            "risk_level": "quota_exceeded",
            "citation_type": "quota_exceeded",
            "reason": "Gemini API quota exceeded"
        }

    return {
        "flag": None,
        "risk_level": "error",
        "citation_type": "error",
        "reason": error_message
    }