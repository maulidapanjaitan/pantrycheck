# === Stage 19: Смена статуса ===
# Project: PantryCheck
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ProductStatus(str, Enum):
    ACTIVE = "active"
    QUARANTINE = "quarantine"
    EXPIRED = "expired"
    DISCARDED = "discarded"
    SOLD = "sold"


class StatusTransitionError(Exception):
    def __init__(self, from_status, to_status, message):
        self.from_status = from_status
        self.to_status = to_status
        self.message = message
        super().__init__(message)


@dataclass
class StatusChange:
    from_status: ProductStatus
    to_status: ProductStatus
    reason: str
    changed_by: Optional[str] = None
    changed_at: Optional[str] = None


_TRANSITIONS = {
    ProductStatus.ACTIVE: {
        ProductStatus.QUARANTINE: "suspected spoilage before expiry",
        ProductStatus.SOLD: "product sold to customer",
        ProductStatus.DISCARDED: "removed before expiry",
    },
    ProductStatus.QUARANTINE: {
        ProductStatus.ACTIVE: "quality check passed",
        ProductStatus.EXPIRED: "still quarantined after expiry",
        ProductStatus.DISCARDED: "quarantined product removed",
    },
    ProductStatus.EXPIRED: {
        ProductStatus.DISCARDED: "expired product removed",
    },
    ProductStatus.DISCARDED: {
        # terminal state
    },
    ProductStatus.SOLD: {
        # terminal state
    },
}


def is_valid_transition(from_status, to_status):
    return to_status in _TRANSITIONS.get(from_status, set())


def build_change(from_status, to_status, reason, changed_by=None):
    if not reason or not reason.strip():
        raise ValueError("reason must not be empty")
    if not is_valid_transition(from_status, to_status):
        raise StatusTransitionError(
            from_status, to_status,
            f"transition from {from_status.value} to {to_status.value} is not allowed"
        )
    return StatusChange(
        from_status=from_status,
        to_status=to_status,
        reason=reason.strip(),
        changed_by=changed_by,
    )


def apply_change(product_status, change: StatusChange):
    if change.from_status != product_status:
        raise StatusTransitionError(
            product_status, change.to_status,
            f"product is in status {product_status.value}, "
            f"not {change.from_status.value}"
        )
    return change.to_status


def summarize_change(change: StatusChange):
    return (
        f"status changed from {change.from_status.value} "
        f"to {change.to_status.value}, reason: {change.reason}"
    )
