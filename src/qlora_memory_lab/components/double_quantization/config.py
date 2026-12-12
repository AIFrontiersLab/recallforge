"""Static configuration for the Double Quantization component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DoubleQuantizationConfig:
    name: str = "double_quantization"
    display_name: str = 'Double Quantization'
    role: str = "enrich"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Quantizes the quantization constants themselves.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = DoubleQuantizationConfig()
