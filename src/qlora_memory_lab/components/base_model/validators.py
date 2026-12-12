"""Pre- and post-conditions for Base Model.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from qlora_memory_lab.components.base_model.config import BaseModelConfig
from qlora_memory_lab.components.base_model.errors import BaseModelContractViolation
from qlora_memory_lab.components.base_model.models import BaseModelInput


def validate_input(ctx, config: BaseModelConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise BaseModelContractViolation(
            "too many candidates for base_model",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: BaseModelInput, config: BaseModelConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise BaseModelContractViolation("duplicate candidate ids after base_model")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise BaseModelContractViolation(
                "base_model introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise BaseModelContractViolation("base_model produced an unsorted ranking")
