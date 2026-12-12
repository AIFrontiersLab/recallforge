"""Static configuration for the Base Model component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BaseModelConfig:
    name: str = "base_model"
    display_name: str = 'Base Model'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'A pre-trained LLM (e.g., Llama-2-7b) loaded in 4-bit NormalFloat (NF4) precision.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = BaseModelConfig()
