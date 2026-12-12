"""Base Model.

A pre-trained LLM (e.g., Llama-2-7b) loaded in 4-bit NormalFloat (NF4) precision.
"""

from qlora_memory_lab.components.base_model.adapter import ROLE, build
from qlora_memory_lab.components.base_model.config import CONFIG, BaseModelConfig
from qlora_memory_lab.components.base_model.errors import BaseModelError
from qlora_memory_lab.components.base_model.service import BaseModelService

__all__ = ["CONFIG", "ROLE", "build", "BaseModelConfig", "BaseModelError", "BaseModelService"]
