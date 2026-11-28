# EvidenceContradictionLab — measured local run

Typed-fact consistency checks for authored retrieval evidence. Does not extract facts from prose or infer natural-language contradiction like an LLM claim auditor.

## Results

```json
{
  "conflicts": [
    {
      "a": "a",
      "b": "b",
      "entity": "queue",
      "field": "state",
      "time": 10
    }
  ],
  "checks": [
    "Only same-entity same-field same-time disagreement flagged",
    "Time-separated state changes are not contradictions"
  ],
  "scope": "Typed-fact consistency checks for authored retrieval evidence. Does not extract facts from prose or infer natural-language contradiction like an LLM claim auditor."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
