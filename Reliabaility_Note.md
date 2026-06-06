# Reliability Note

## Failure Mode

This project focuses on detecting fabricated citations in AI-generated content.

Examples include:

* Fabricated organizations
* Invented reports
* Unsupported authority claims
* Unverifiable references

## Evaluation Approach

A benchmark of six manually curated test cases was created.

The benchmark contains:

* Positive examples that should be flagged
* Negative examples that should not be flagged

This allows measurement of detector behavior rather than relying solely on manual testing.

## Observed Weaknesses

### Incomplete JSON Responses

During development, the Gemini model occasionally returned incomplete JSON outputs.

Example:

```json
{
  "flag": false
}
```

This was addressed by adding schema normalization and default values.

### API Quota Limitations

The Gemini free-tier API occasionally returned:

```text
429 RESOURCE_EXHAUSTED
```

To prevent failures, structured error handling was added.

## Reliability Tradeoff

The detector prioritizes identifying suspicious citations while minimizing false positives on legitimate sources.

Some ambiguous references remain challenging because the system relies on LLM reasoning rather than direct source verification.

## Future Work

* Retrieval-based verification
* Web search validation
* Confidence scores
* Multi-model agreement checking
