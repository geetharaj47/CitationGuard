# CitationGuard – Project Write-Up

## What I Built

I built CitationGuard, an AI reliability tool designed to detect fabricated, hallucinated, or unverifiable citations in AI-generated text.

The system accepts a text passage as input and returns a structured JSON verdict indicating whether the citation should be flagged.

The detector is exposed through a FastAPI API and includes an evaluation pipeline for benchmarking and testing.

---

## Key Design Decisions

### 1. Focus on a Specific Reliability Problem

Rather than attempting to detect every type of AI hallucination, I focused specifically on fabricated citations.

Examples include:

* Invented organizations
* Fabricated reports
* Unsupported authority claims

This narrowed scope made the detector easier to evaluate and improve.

### 2. Structured Output

The detector returns:

* flag
* risk_level
* citation_type
* reason

instead of free-form text.

This makes the output easier to consume programmatically and integrate into larger systems.

### 3. Benchmark-Based Evaluation

I created a benchmark consisting of six manually curated examples containing both suspicious and legitimate citations.

This enabled quantitative evaluation instead of relying solely on manual inspection.

---

## Where the AI Produced Weak Output

During development, Gemini occasionally returned incomplete JSON responses.

For example:

```json
{
  "flag": false
}
```

instead of returning all required fields.

This caused parsing issues and inconsistent outputs.

---

## How I Identified the Problem

To test the detector, I created a benchmark dataset and repeatedly evaluated the system using `evaluate.py`.

While reviewing benchmark results and inspecting the generated `results.json` file, I observed incomplete responses and inconsistent output formats.

This testing process revealed reliability issues that would not have been obvious from a few manual tests.

---

## How I Fixed It

I implemented schema normalization and default values to ensure every response contains:

* flag
* risk_level
* citation_type
* reason

even when the model returns incomplete JSON.

This improved robustness and prevented runtime failures.

---

## Reliability Challenges

The Gemini free-tier API occasionally returned:

```text
429 RESOURCE_EXHAUSTED
```

during evaluation.

To prevent crashes, I added structured exception handling and graceful fallback responses for quota-related failures.

---

## Evaluation Results

The benchmark contains six manually curated examples covering both suspicious and legitimate citations.

The detector successfully identifies fabricated organizations, fabricated reports, and unverifiable authority claims while avoiding false positives on well-known legitimate sources such as:

* OpenAI GPT-4 Technical Report
* World Health Organization
* Nature Journal

---

## Future Improvements

Potential improvements include:

* Retrieval-based verification
* Web-based source validation
* Confidence scoring
* Multi-model consensus checking
* Citation database integration

These additions could improve reliability beyond LLM-only reasoning.
