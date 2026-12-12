"""Activation Checkpointing.

Recomputes activations during the backward pass instead of storing them.
"""

from qlora_memory_lab.components.activation_checkpointing.adapter import ROLE, build
from qlora_memory_lab.components.activation_checkpointing.config import CONFIG, ActivationCheckpointingConfig
from qlora_memory_lab.components.activation_checkpointing.errors import ActivationCheckpointingError
from qlora_memory_lab.components.activation_checkpointing.service import ActivationCheckpointingService

__all__ = ["CONFIG", "ROLE", "build", "ActivationCheckpointingConfig", "ActivationCheckpointingError", "ActivationCheckpointingService"]
