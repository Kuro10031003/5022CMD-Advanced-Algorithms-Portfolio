"""Reusable linear-probing hash table for Question 1."""

from typing import Optional
from medicine import Medicine


_DELETED = object()


class LinearProbingHashTable:
    """Hash table that resolves collisions through linear probing."""

    def __init__(self, size: int = 31) -> None:
        if size <= 0:
            raise ValueError("Hash-table size must be positive.")
        # Each bucket is one position in a fixed-size Python list.
        self._buckets: list[Optional[Medicine] | object] = [None] * size
        self._count = 0

    @property
    def size(self) -> int:
        return len(self._buckets)

    @property
    def count(self) -> int:
        return self._count

    def _hash(self, key: int) -> int:
        """Map an integer key to a valid bucket index."""
        return key % self.size

    def insert(self, medicine: Medicine) -> bool:
        """Insert a medicine or update it when the product ID already exists."""
        start_index = self._hash(medicine.product_id)
        first_deleted_index: Optional[int] = None

        for step in range(self.size):
            index = (start_index + step) % self.size
            bucket = self._buckets[index]

            if bucket is _DELETED:
                if first_deleted_index is None:
                    first_deleted_index = index
                continue

            if bucket is None:
                target_index = (
                    first_deleted_index if first_deleted_index is not None else index
                )
                self._buckets[target_index] = medicine
                self._count += 1
                return True

            if isinstance(bucket, Medicine) and bucket.product_id == medicine.product_id:
                self._buckets[index] = medicine
                return True

        if first_deleted_index is not None:
            self._buckets[first_deleted_index] = medicine
            self._count += 1
            return True

        return False

    def search(self, product_id: int) -> Optional[Medicine]:
        """Return the medicine for product_id, or None when it is not found."""
        start_index = self._hash(product_id)

        for step in range(self.size):
            index = (start_index + step) % self.size
            bucket = self._buckets[index]

            if bucket is None:
                return None

            if bucket is _DELETED:
                continue

            if isinstance(bucket, Medicine) and bucket.product_id == product_id:
                return bucket

        return None

    def delete(self, product_id: int) -> bool:
        """Delete an item by placing a tombstone in its bucket."""
        start_index = self._hash(product_id)

        for step in range(self.size):
            index = (start_index + step) % self.size
            bucket = self._buckets[index]

            if bucket is None:
                return False

            if bucket is _DELETED:
                continue

            if isinstance(bucket, Medicine) and bucket.product_id == product_id:
                self._buckets[index] = _DELETED
                self._count -= 1
                return True

        return False

    def items(self) -> list[Medicine]:
        """Return all active records in bucket order."""
        return [
            bucket
            for bucket in self._buckets
            if isinstance(bucket, Medicine)
        ]

    def bucket_view(self) -> list[tuple[int, str]]:
        """Return a readable view of every bucket for demonstrations."""
        result: list[tuple[int, str]] = []
        for index, bucket in enumerate(self._buckets):
            if bucket is None:
                value = "EMPTY"
            elif bucket is _DELETED:
                value = "DELETED"
            else:
                value = f"ID {bucket.product_id}: {bucket.name}"
            result.append((index, value))
        return result

    def load_factor(self) -> float:
        return self._count / self.size
