# === Stage 20: История изменений ===
# Project: PantryCheck
import datetime


class ProductChange:
    def __init__(self, field, old_value, new_value, reason):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.reason = reason
        self.timestamp = datetime.datetime.now().isoformat()

    def to_dict(self):
        return {
            'timestamp': self.timestamp,
            'field': self.field,
            'old_value': self.old_value,
            'new_value': self.new_value,
            'reason': self.reason,
        }


class ProductHistory:
    def __init__(self):
        self._changes = []

    def add(self, change):
        self._changes.append(change)

    def get_changes(self):
        return list(self._changes)

    def clear(self):
        self._changes.clear()

    def __len__(self):
        return len(self._changes)
