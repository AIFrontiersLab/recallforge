# Quantization Engine

Utilizes bitsandbytes library for 4-bit quantization.

| Property | Value |
|---|---|
| Stage | `quantization_engine` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/qlora_memory_lab/components/quantization_engine/` |
| Tests | `tests/unit/components/test_component_quantization_engine.py` |

## Behaviour

Blends upstream prior scores with query-aware relevance and reorders candidates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Output is sorted by descending score.

## On failure

Run degrades; fallback restores upstream prior order.

## Metrics

- `component_quantization_engine_runs_total`
- `component_quantization_engine_candidates_out` (histogram)
- `component_quantization_engine_removed_total`
