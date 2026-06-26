"""Reusable Divide-and-Conquer algorithms for Question 2."""

from __future__ import annotations

from collections.abc import Callable
from typing import Optional

from transaction import Transaction


KeyFunction = Callable[[Transaction], int | float | str]


def merge_sort(
    transactions: list[Transaction],
    key: KeyFunction = lambda transaction: transaction.transaction_id,
    stats: Optional[dict[str, int]] = None,
    trace: bool = False,
    depth: int = 0,
) -> list[Transaction]:
    """
    Sort and return a new list using Merge Sort.

    Divide: split the list into two halves.
    Conquer: recursively sort both halves.
    Combine: merge the two sorted halves.
    """
    if stats is not None:
        stats["recursive_calls"] = stats.get("recursive_calls", 0) + 1

    if trace:
        ids = [transaction.transaction_id for transaction in transactions]
        print(f"{'  ' * depth}merge_sort({ids})")

    # Base case: a list with zero or one item is already sorted.
    if len(transactions) <= 1:
        return transactions.copy()

    # DIVIDE: split the input into left and right halves.
    middle = len(transactions) // 2
    left_half = transactions[:middle]
    right_half = transactions[middle:]

    # CONQUER: recursively sort each half.
    sorted_left = merge_sort(left_half, key, stats, trace, depth + 1)
    sorted_right = merge_sort(right_half, key, stats, trace, depth + 1)

    # COMBINE: merge the two sorted halves into one sorted result.
    return merge(sorted_left, sorted_right, key)


def merge(
    left: list[Transaction],
    right: list[Transaction],
    key: KeyFunction,
) -> list[Transaction]:
    """Combine two sorted lists into one sorted list."""
    merged: list[Transaction] = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if key(left[left_index]) <= key(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def binary_search(
    sorted_transactions: list[Transaction],
    target_id: int,
) -> Optional[Transaction]:
    """Find target_id in a list sorted by transaction ID."""
    low = 0
    high = len(sorted_transactions) - 1

    while low <= high:
        middle = (low + high) // 2
        middle_transaction = sorted_transactions[middle]

        if middle_transaction.transaction_id == target_id:
            return middle_transaction
        if target_id < middle_transaction.transaction_id:
            high = middle - 1
        else:
            low = middle + 1

    return None


def linear_search(
    transactions: list[Transaction],
    target_id: int,
) -> Optional[Transaction]:
    """Find target_id by examining records from the start of the list."""
    for transaction in transactions:
        if transaction.transaction_id == target_id:
            return transaction
    return None
