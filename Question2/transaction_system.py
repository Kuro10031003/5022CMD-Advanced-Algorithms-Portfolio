"""
Question 2 - Online Shopping Transaction System
Merge Sort, Binary Search and Linear Search.
"""

from __future__ import annotations

import argparse
import statistics
import time
from typing import Optional

from divide_and_conquer import binary_search, linear_search, merge_sort
from transaction import Transaction


HEADER = (
    f"{'Transaction ID':<14} {'Customer':<20} {'Product':<24} "
    f"{'Amount':<12} {'Date'}"
)
LINE = "-" * 92


def create_sample_transactions() -> list[Transaction]:
    """Return 15 transactions in an intentionally unsorted order."""
    return [
        Transaction(1048, "Aina Rahman", "Wireless Mouse", 69.90, "04/06/2026"),
        Transaction(1012, "Jason Lim", "Mechanical Keyboard", 189.00, "27/05/2026"),
        Transaction(1075, "Nur Izzah", "USB-C Hub", 89.50, "11/06/2026"),
        Transaction(1003, "Daniel Tan", "Laptop Stand", 79.90, "22/05/2026"),
        Transaction(1061, "Mei Chen", "Webcam", 149.00, "08/06/2026"),
        Transaction(1029, "Harith Azman", "Portable SSD", 299.00, "30/05/2026"),
        Transaction(1090, "Siti Hajar", "Noise-Cancelling Headset", 259.90, "16/06/2026"),
        Transaction(1036, "Kavin Raj", "Smart Watch", 219.00, "01/06/2026"),
        Transaction(1054, "Samantha Lee", "Power Bank", 99.90, "06/06/2026"),
        Transaction(1008, "Amir Hakim", "Bluetooth Speaker", 129.00, "25/05/2026"),
        Transaction(1082, "Grace Wong", "Fitness Tracker", 159.90, "13/06/2026"),
        Transaction(1021, "Farah Nadia", "Phone Case", 35.00, "29/05/2026"),
        Transaction(1068, "Marcus Ong", "Gaming Controller", 179.90, "09/06/2026"),
        Transaction(1041, "Priya Nair", "Desk Lamp", 59.90, "03/06/2026"),
        Transaction(1097, "Adam Lee", "Mini Projector", 349.00, "19/06/2026"),
    ]


def display_transactions(transactions: list[Transaction]) -> None:
    print(HEADER)
    print(LINE)
    if not transactions:
        print("No transaction records are available.")
        return
    for transaction in transactions:
        print(transaction)


def read_int(prompt: str, minimum: Optional[int] = None) -> int:
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid whole number.")


def read_float(prompt: str, minimum: float = 0.0) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                raise ValueError
            return value
        except ValueError:
            print(f"Please enter a number greater than or equal to {minimum}.")


def insert_transaction(transactions: list[Transaction]) -> None:
    print("\nINSERT TRANSACTION")
    transaction_id = read_int("Transaction ID: ", 1)
    if linear_search(transactions, transaction_id) is not None:
        print("Insert failed: that transaction ID already exists.")
        return

    customer_name = input("Customer name: ").strip()
    product_name = input("Product name: ").strip()
    amount = read_float("Amount (RM): ")
    transaction_date = input("Transaction date (DD/MM/YYYY): ").strip()

    try:
        transaction = Transaction(
            transaction_id,
            customer_name,
            product_name,
            amount,
            transaction_date,
        )
    except ValueError as error:
        print(f"Insert failed: {error}")
        return

    transactions.append(transaction)
    print("Transaction inserted successfully. The list is now unsorted.")


def sort_by_transaction_id(
    transactions: list[Transaction],
    trace: bool = False,
) -> tuple[list[Transaction], int]:
    stats: dict[str, int] = {}
    sorted_transactions = merge_sort(
        transactions,
        key=lambda transaction: transaction.transaction_id,
        stats=stats,
        trace=trace,
    )
    return sorted_transactions, stats.get("recursive_calls", 0)


def perform_binary_search(transactions: list[Transaction], target_id: int) -> None:
    sorted_transactions, _ = sort_by_transaction_id(transactions)
    result = binary_search(sorted_transactions, target_id)

    if result is None:
        print(f"Binary Search: transaction {target_id} was not found.")
    else:
        print("Binary Search result:")
        print(HEADER)
        print(LINE)
        print(result)


def perform_linear_search(transactions: list[Transaction], target_id: int) -> None:
    result = linear_search(transactions, target_id)

    if result is None:
        print(f"Linear Search: transaction {target_id} was not found.")
    else:
        print("Linear Search result:")
        print(HEADER)
        print(LINE)
        print(result)


def performance_comparison(transactions: list[Transaction]) -> None:
    """Compare measured operation times using repeated runs and report averages."""
    rounds = 10
    repetitions = 5_000
    existing_id = 1075
    missing_id = 9999

    merge_sort_times: list[int] = []
    binary_search_times: list[int] = []
    linear_search_times: list[int] = []

    sorted_transactions, _ = sort_by_transaction_id(transactions)

    for _ in range(rounds):
        start = time.perf_counter_ns()
        for _ in range(repetitions):
            merge_sort(
                transactions,
                key=lambda transaction: transaction.transaction_id,
            )
        merge_sort_times.append(time.perf_counter_ns() - start)

        start = time.perf_counter_ns()
        for _ in range(repetitions):
            binary_search(sorted_transactions, existing_id)
            binary_search(sorted_transactions, missing_id)
        binary_search_times.append(time.perf_counter_ns() - start)

        start = time.perf_counter_ns()
        for _ in range(repetitions):
            linear_search(transactions, existing_id)
            linear_search(transactions, missing_id)
        linear_search_times.append(time.perf_counter_ns() - start)

    print("\nALGORITHM PERFORMANCE COMPARISON")
    print(LINE)
    print(f"Dataset size        : {len(transactions)} transactions")
    print(f"Rounds              : {rounds}")
    print(f"Repetitions/round   : {repetitions:,}")
    print(f"Existing search ID  : {existing_id}")
    print(f"Missing search ID   : {missing_id}")
    print("\nRound | Merge Sort (ns) | Binary Search (ns) | Linear Search (ns)")
    print("-" * 69)

    for index in range(rounds):
        print(
            f"{index + 1:>5} | {merge_sort_times[index]:>15,} | "
            f"{binary_search_times[index]:>18,} | "
            f"{linear_search_times[index]:>18,}"
        )

    print("-" * 69)
    print(f"Average Merge Sort    : {statistics.mean(merge_sort_times):,.0f} ns")
    print(f"Average Binary Search : {statistics.mean(binary_search_times):,.0f} ns")
    print(f"Average Linear Search : {statistics.mean(linear_search_times):,.0f} ns")
    print(
        "Note: Merge Sort processes the whole dataset, while each search finds one target."
    )


def display_complexity_table() -> None:
    print("\nTIME COMPLEXITY TABLE")
    print("-" * 67)
    print(f"{'Algorithm':<20} {'Best Case':<14} {'Average Case':<16} {'Worst Case'}")
    print("-" * 67)
    print(f"{'Merge Sort':<20} {'O(n log n)':<14} {'O(n log n)':<16} {'O(n log n)'}")
    print(f"{'Binary Search':<20} {'O(1)':<14} {'O(log n)':<16} {'O(log n)'}")
    print(f"{'Linear Search':<20} {'O(1)':<14} {'O(n)':<16} {'O(n)'}")


def print_menu() -> None:
    print("\n" + "=" * 62)
    print("       ONLINE SHOPPING TRANSACTION MANAGEMENT SYSTEM")
    print("=" * 62)
    print("1. Display all transactions")
    print("2. Sort by transaction ID using Merge Sort")
    print("3. Search by transaction ID using Binary Search")
    print("4. Search by transaction ID using Linear Search")
    print("5. Insert a new transaction (advanced feature)")
    print("6. Sort by amount using Merge Sort (advanced feature)")
    print("7. Show recursive calls with a trace (advanced feature)")
    print("8. Compare algorithm execution times")
    print("9. Display time-complexity table")
    print("0. Exit")


def run_demo() -> None:
    transactions = create_sample_transactions()

    print("QUESTION 2 AUTOMATIC DEMONSTRATION")
    print("\nA. TRANSACTIONS BEFORE SORTING")
    display_transactions(transactions)

    sorted_transactions, recursive_calls = sort_by_transaction_id(transactions)
    print("\nB. TRANSACTIONS AFTER MERGE SORT BY TRANSACTION ID")
    display_transactions(sorted_transactions)
    print(f"\nRecursive calls made: {recursive_calls}")

    print("\nC. BINARY SEARCH FOR EXISTING TRANSACTION 1012")
    perform_binary_search(transactions, 1012)

    print("\nD. BINARY SEARCH FOR NON-EXISTING TRANSACTION 9999")
    perform_binary_search(transactions, 9999)

    print("\nE. LINEAR SEARCH FOR EXISTING TRANSACTION 1012")
    perform_linear_search(transactions, 1012)

    print("\nF. SORT BY AMOUNT USING MERGE SORT")
    amount_sorted = merge_sort(
        transactions,
        key=lambda transaction: transaction.amount,
    )
    display_transactions(amount_sorted)

    display_complexity_table()
    performance_comparison(transactions)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run an automatic demonstration suitable for output evidence.",
    )
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    transactions = create_sample_transactions()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_transactions(transactions)
        elif choice == "2":
            print("\nBefore sorting:")
            display_transactions(transactions)
            transactions, recursive_calls = sort_by_transaction_id(transactions)
            print("\nAfter sorting by transaction ID:")
            display_transactions(transactions)
            print(f"Recursive calls made: {recursive_calls}")
        elif choice == "3":
            target_id = read_int("Enter transaction ID: ", 1)
            perform_binary_search(transactions, target_id)
        elif choice == "4":
            target_id = read_int("Enter transaction ID: ", 1)
            perform_linear_search(transactions, target_id)
        elif choice == "5":
            insert_transaction(transactions)
        elif choice == "6":
            transactions = merge_sort(
                transactions,
                key=lambda transaction: transaction.amount,
            )
            print("Transactions sorted by amount using Merge Sort.")
            display_transactions(transactions)
        elif choice == "7":
            print("\nMERGE SORT RECURSION TRACE")
            transactions, recursive_calls = sort_by_transaction_id(
                transactions,
                trace=True,
            )
            print(f"Total recursive calls: {recursive_calls}")
        elif choice == "8":
            performance_comparison(transactions)
        elif choice == "9":
            display_complexity_table()
        elif choice == "0":
            print("Thank you for using the Transaction Management System.")
            break
        else:
            print("Invalid choice. Please choose from 0 to 9.")


if __name__ == "__main__":
    main()
