"""Static configuration for the Quantization Engine component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QuantizationEngineConfig:
    name: str = "quantization_engine"
    display_name: str = 'Quantization Engine'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Utilizes bitsandbytes library for 4-bit quantization.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = QuantizationEngineConfig()
