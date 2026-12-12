"""Quantization Engine.

Utilizes bitsandbytes library for 4-bit quantization.
"""

from qlora_memory_lab.components.quantization_engine.adapter import ROLE, build
from qlora_memory_lab.components.quantization_engine.config import CONFIG, QuantizationEngineConfig
from qlora_memory_lab.components.quantization_engine.errors import QuantizationEngineError
from qlora_memory_lab.components.quantization_engine.service import QuantizationEngineService

__all__ = ["CONFIG", "ROLE", "build", "QuantizationEngineConfig", "QuantizationEngineError", "QuantizationEngineService"]
