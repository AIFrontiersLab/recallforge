"""Port and registry adapter for Base Model.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from qlora_memory_lab.components.base_model.config import CONFIG
from qlora_memory_lab.components.base_model.service import BaseModelService
from qlora_memory_lab.domain.models import PipelineContext

ROLE = CONFIG.role


class BaseModelPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> BaseModelService:
    return BaseModelService(services)
