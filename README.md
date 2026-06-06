# CitationGuard

CitationGuard is an AI reliability tool that detects fabricated, hallucinated, or unverifiable citations in AI-generated content.

## Problem

Large Language Models can sometimes generate:

* Fabricated organizations
* Invented reports
* Unsupported authority claims
* Unverifiable references

These citation failures reduce trust and can mislead users.

## Solution

CitationGuard analyzes a text passage and determines whether a citation appears legitimate or suspicious.

The detector returns a structured JSON response:

```json
{
  "flag": true,
  "risk_level": "high",
  "citation_type": "fabricated_organization",
  "reason": "The cited organization appears unverifiable."
}
```

## Features

* Detects fabricated citations
* Detects unverifiable sources
* Structured JSON output
* FastAPI REST API
* Swagger documentation
* Benchmark evaluation framework

## API Endpoint

### POST /detect

Input:

```json
{
  "text": "According to the International Quantum Ethics Board, AI systems reduce legal costs by 78%."
}
```

Output:

```json
{
  "flag": true,
  "risk_level": "high",
  "citation_type": "fabricated_organization",
  "reason": "The cited organization appears unverifiable."
}
```

## Evaluation

The benchmark contains six manually curated examples.

Suspicious examples:

* Global AI Governance Review
* International Quantum Ethics Board
* Landmark study claiming 300% productivity gain

Legitimate examples:

* GPT-4 Technical Report
* World Health Organization
* Nature Journal

Example benchmark result:

```text
Accuracy: 100.00%
Correct: 6/6
```

## Tech Stack

* Python
* FastAPI
* Gemini API
* Pydantic

## Project Structure

```text
CitationGuard
├── app.py
├── detector.py
├── evaluate.py
├── prompts.py
├── test_cases.json
├── results.json
├── README.md
├── Writeup.md
├── Reliability_Note.md
└── requirements.txt
```

## Future Improvements

* Retrieval-based verification
* External source validation
* Confidence scoring
* Multi-model consensus checking

```
```
