# CitationGuard

CitationGuard is a lightweight AI reliability tool that detects fabricated, hallucinated, or unverifiable citations in AI-generated text.

The system analyzes a text passage and returns a structured verdict indicating whether the citation should be flagged as suspicious.

## Features

* Detects fabricated organizations
* Detects fabricated reports and publications
* Detects vague or unverifiable authority claims
* Returns structured JSON output
* Includes an evaluation pipeline with benchmark test cases
* Exposes functionality through a FastAPI API

## Tech Stack

* Python
* FastAPI
* Google Gemini API
* JSON
* Git/GitHub

## API Response Format

Example response:

```json
{
  "flag": true,
  "risk_level": "high",
  "citation_type": "fabricated_organization",
  "reason": "The cited organization appears to be unverifiable."
}
```

## Example Detection

Input:

```text
According to the International Quantum Ethics Board, AI systems reduce legal costs by 78%.
```

Output:

```json
{
  "flag": true,
  "risk_level": "high",
  "citation_type": "fabricated_organization"
}
```

## Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

Run the API:

```bash
uvicorn app:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Evaluation

Run benchmark evaluation:

```bash
python evaluate.py
```

## Additional Documentation

* Writeup.md
* Reliability_Note.md

## Author

Geetha Raj
Protofine Internship Task Submission
