# CitationGuard – Project Write-Up

## What I Built

I built CitationGuard, an AI reliability tool that detects fabricated, hallucinated, or unverifiable citations in AI-generated text.

The system takes a text passage as input and returns a structured JSON verdict indicating whether the citation should be flagged.

The detector is exposed through a FastAPI API and includes an evaluation pipeline for benchmarking.

---

## Key Design Decisions

### Focus on One Failure Mode

Rather than attempting to detect all AI hallucinations, I focused on a specific reliability problem: fabricated citations.

Examples include:

* Invented organizations
* Fabricated reports
* Unsupported authority claims

This allowed the detector to remain focused and measurable.

### Structured Output

The system returns:

* flag
* risk_level
* citation_type
* reason

instead of free-form text.

This makes the detector easier to integrate into downstream systems.

### Benchmark Evaluation

I created six manually curated test cases covering both suspicious and legitimate citations.

This allowed quantitative evaluation rather than relying only on manual testing.

---

## Where the AI Produced Weak Output

During development, Gemini occasionally returned incomplete JSON outputs that did not follow the required schema.

Example:

{
"flag": false
}

instead of returning all required fields.

To address this, I implemented schema normalization and default values for missing fields.

---

## Reliability Challenges

The Gemini free-tier API occasionally returned:

429 RESOURCE_EXHAUSTED

during evaluation.

To prevent failures, structured error handling was added so quota-related issues do not crash the application.

---

## Evaluation Results

The benchmark contained six manually curated examples.

Five examples were successfully evaluated and correctly classified.

One example was interrupted by API quota limitations and was handled gracefully through structured error handling.

---

## Future Improvements

* Retrieval-based verification
* Web-based source validation
* Confidence scoring
* Multi-model consensus checking
