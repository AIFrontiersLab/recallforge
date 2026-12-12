# Components (C4 level 3)

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `lora_adapters` (LoRA Adapters) | `ingest` | yes | [component](../components/lora_adapters.md) |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `double_quantization` (Double Quantization) | `enrich` | no | [component](../components/double_quantization.md) |
| 4 | `activation_checkpointing` (Activation Checkpointing) | `enrich` | no | [component](../components/activation_checkpointing.md) |
| 5 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](../components/ranking_cache.md) |
| 6 | `base_model` (Base Model) | `score` | no | [component](../components/base_model.md) |
| 7 | `quantization_engine` (Quantization Engine) | `score` | no | [component](../components/quantization_engine.md) |
| 8 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 9 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 10 | `answer_assembly` (Answer Assembly) | `answer` | yes | built-in |

Each concept component follows the same internal layout so reviewers can navigate
any of them blind: `config.py`, `port.py`, `service.py`, `validators.py`, `models.py`,
`metrics.py`, `errors.py`, `adapter.py`.
