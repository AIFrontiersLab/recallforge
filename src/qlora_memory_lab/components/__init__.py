"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from qlora_memory_lab.components.activation_checkpointing import adapter as _activation_checkpointing
from qlora_memory_lab.components.base_model import adapter as _base_model
from qlora_memory_lab.components.double_quantization import adapter as _double_quantization
from qlora_memory_lab.components.lora_adapters import adapter as _lora_adapters
from qlora_memory_lab.components.quantization_engine import adapter as _quantization_engine
from qlora_memory_lab.components.ranking_cache import adapter as _ranking_cache

COMPONENT_FACTORIES = {
    "base_model": (_base_model.ROLE, _base_model.build),
    "lora_adapters": (_lora_adapters.ROLE, _lora_adapters.build),
    "quantization_engine": (_quantization_engine.ROLE, _quantization_engine.build),
    "double_quantization": (_double_quantization.ROLE, _double_quantization.build),
    "activation_checkpointing": (_activation_checkpointing.ROLE, _activation_checkpointing.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
}
