# === Stage 18: Статусы записей ===
# Project: PantryCheck
LIFECYCLE_STATUS = ("fresh", "near_expiry", "expired")


class LifecycleStatus:
    def __init__(self, value):
        if value not in LIFECYCLE_STATUS:
            raise ValueError(f"Недопустимый статус: {value!r}")
        self.value = value

    def __repr__(self):
        return f"LifecycleStatus({self.value!r})"


class Lifecycle:
    TRANSITIONS = {
        "fresh": ("near_expiry",),
        "near_expiry": ("expired",),
        "expired": (),
    }

    @classmethod
    def is_valid_transition(cls, from_status, to_status):
        return to_status in cls.TRANSITIONS.get(from_status, ())

    @classmethod
    def transition(cls, product_status, new_status):
        if not cls.is_valid_transition(product_status, new_status):
            raise ValueError(
                f"Недопустимый переход: {product_status!r} -> {new_status!r}"
            )
        return new_status
