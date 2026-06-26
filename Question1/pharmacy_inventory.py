"""
Question 1 - Pharmacy Inventory System
Hash Table with Linear Probing and performance comparison with a 1-D array.
"""

from __future__ import annotations

import argparse
import statistics
import time
from typing import Optional

from linear_probing_hash_table import LinearProbingHashTable
from medicine import Medicine


HEADER = (
    f"{'ID':<10} {'Medicine':<22} {'Category':<15} "
    f"{'Price':<11} {'Quantity':<10} {'Expiry Date'}"
)
LINE = "-" * 86


def create_sample_records() -> list[Medicine]:
    """Return an intentionally unsorted set of pharmacy records."""
    return [
        Medicine(104, "Paracetamol 500mg", "Tablet", 8.50, 120, "18/12/2027"),
        Medicine(135, "Cough Relief", "Syrup", 15.90, 45, "09/08/2027"),
        Medicine(166, "Vitamin C 1000mg", "Supplement", 28.00, 60, "25/03/2028"),
        Medicine(197, "Antacid Chewable", "Tablet", 12.40, 55, "14/11/2027"),
        Medicine(228, "Allergy Relief", "Tablet", 10.80, 38, "03/06/2027"),
        Medicine(109, "Pain Relief Gel", "Topical", 18.70, 24, "21/01/2028"),
        Medicine(140, "ORS Sachets", "Sachet", 6.90, 80, "30/09/2027"),
        Medicine(171, "Zinc 25mg", "Supplement", 20.50, 42, "12/05/2028"),
        Medicine(202, "Eye Drops", "Drops", 13.20, 30, "07/02/2027"),
        Medicine(233, "Nasal Spray", "Spray", 17.30, 28, "19/10/2027"),
        Medicine(114, "Ibuprofen 200mg", "Tablet", 9.60, 95, "28/07/2027"),
        Medicine(145, "Probiotic Capsules", "Supplement", 32.90, 34, "15/04/2028"),
        Medicine(176, "Throat Lozenges", "Lozenge", 7.80, 70, "11/12/2027"),
        Medicine(207, "Calamine Lotion", "Topical", 11.50, 26, "23/05/2027"),
        Medicine(238, "Multivitamin", "Supplement", 35.00, 40, "17/08/2028"),
    ]


def build_inventory() -> tuple[LinearProbingHashTable, list[Medicine]]:
    records = create_sample_records()
    table = LinearProbingHashTable(size=37)
    for medicine in records:
        if not table.insert(medicine):
            raise RuntimeError("The sample dataset could not fit in the hash table.")
    return table, records.copy()


def display_records(records: list[Medicine]) -> None:
    print(HEADER)
    print(LINE)
    if not records:
        print("No medicine records are available.")
        return
    for medicine in records:
        print(medicine)


def linear_search(records: list[Medicine], product_id: int) -> Optional[Medicine]:
    for medicine in records:
        if medicine.product_id == product_id:
            return medicine
    return None


def measure_search_performance(
    table: LinearProbingHashTable,
    records: list[Medicine],
    search_keys: list[int],
    repetitions: int = 20_000,
    rounds: int = 5,
) -> tuple[list[int], list[int]]:
    """Measure repeated searches so the nanosecond readings are large enough to compare."""
    hash_times: list[int] = []
    array_times: list[int] = []

    for _ in range(rounds):
        start = time.perf_counter_ns()
        for _ in range(repetitions):
            for key in search_keys:
                table.search(key)
        hash_times.append(time.perf_counter_ns() - start)

        start = time.perf_counter_ns()
        for _ in range(repetitions):
            for key in search_keys:
                linear_search(records, key)
        array_times.append(time.perf_counter_ns() - start)

    return hash_times, array_times


def print_performance_report(
    table: LinearProbingHashTable,
    records: list[Medicine],
) -> None:
    existing_keys = [104, 171, 238]
    missing_keys = [999, 300, 1]
    search_keys = existing_keys + missing_keys

    print("\nSEARCH PERFORMANCE EXPERIMENT")
    print(LINE)
    print(f"Records in each structure : {len(records)}")
    print(f"Hash-table size          : {table.size}")
    print(f"Hash-table load factor   : {table.load_factor():.2f}")
    print(f"Existing search keys     : {existing_keys}")
    print(f"Non-existing search keys : {missing_keys}")
    print("Repeated searches        : 20,000 repetitions per round")

    hash_times, array_times = measure_search_performance(
        table, records, search_keys
    )

    print("\nRound | Hash Table (ns) | 1-D Array (ns)")
    print("-" * 43)
    for round_number, (hash_time, array_time) in enumerate(
        zip(hash_times, array_times), start=1
    ):
        print(f"{round_number:>5} | {hash_time:>15,} | {array_time:>14,}")

    hash_average = statistics.mean(hash_times)
    array_average = statistics.mean(array_times)
    faster_structure = "Hash Table" if hash_average < array_average else "1-D Array"

    print("-" * 43)
    print(f"Average hash-table time : {hash_average:,.0f} ns")
    print(f"Average array time      : {array_average:,.0f} ns")
    print(f"Faster in this run      : {faster_structure}")
    print(
        "Note: Exact timings depend on the computer, current workload and Python runtime."
    )


def read_int(prompt: str, minimum: Optional[int] = None) -> int:
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError
            return value
        except ValueError:
            if minimum is None:
                print("Please enter a valid whole number.")
            else:
                print(f"Please enter a whole number greater than or equal to {minimum}.")


def read_float(prompt: str, minimum: float = 0.0) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                raise ValueError
            return value
        except ValueError:
            print(f"Please enter a number greater than or equal to {minimum}.")


def insert_medicine(
    table: LinearProbingHashTable,
    records: list[Medicine],
) -> None:
    print("\nINSERT MEDICINE")
    product_id = read_int("Product ID: ", 1)
    name = input("Medicine name: ").strip()
    category = input("Category: ").strip()
    price = read_float("Price (RM): ")
    quantity = read_int("Quantity: ", 0)
    expiry_date = input("Expiry date (DD/MM/YYYY): ").strip()

    try:
        medicine = Medicine(
            product_id, name, category, price, quantity, expiry_date
        )
    except ValueError as error:
        print(f"Insert failed: {error}")
        return

    existing = table.search(product_id)
    if table.insert(medicine):
        if existing is None:
            records.append(medicine)
            print("Medicine inserted successfully.")
        else:
            for index, item in enumerate(records):
                if item.product_id == product_id:
                    records[index] = medicine
                    break
            print("Existing medicine updated successfully.")
    else:
        print("Insert failed because the hash table is full.")


def search_medicine(table: LinearProbingHashTable) -> None:
    product_id = read_int("Enter product ID to search: ", 1)
    result = table.search(product_id)
    if result is None:
        print(f"Product ID {product_id} was not found.")
    else:
        print(HEADER)
        print(LINE)
        print(result)


def delete_medicine(
    table: LinearProbingHashTable,
    records: list[Medicine],
) -> None:
    product_id = read_int("Enter product ID to delete: ", 1)
    if table.delete(product_id):
        records[:] = [item for item in records if item.product_id != product_id]
        print("Medicine deleted successfully.")
    else:
        print("Medicine was not found.")


def display_bucket_structure(table: LinearProbingHashTable) -> None:
    print("\nHASH-TABLE BUCKET VIEW")
    print("Index | Bucket content")
    print("-" * 45)
    for index, value in table.bucket_view():
        print(f"{index:>5} | {value}")


def print_menu() -> None:
    print("\n" + "=" * 55)
    print("        LOCAL PHARMACY INVENTORY SYSTEM")
    print("=" * 55)
    print("1. Display all medicines")
    print("2. Insert or update a medicine")
    print("3. Search for a medicine")
    print("4. Delete a medicine (optional feature)")
    print("5. Display hash-table buckets")
    print("6. Run search performance comparison")
    print("0. Exit")


def run_demo() -> None:
    table, records = build_inventory()
    print("QUESTION 1 AUTOMATIC DEMONSTRATION")
    print("\nA. PREDEFINED MEDICINE RECORDS")
    display_records(records)

    print("\nB. EXISTING SEARCH: Product ID 171")
    existing = table.search(171)
    print(existing if existing else "Not found")

    print("\nC. NON-EXISTING SEARCH: Product ID 999")
    missing = table.search(999)
    print(missing if missing else "Product ID 999 was not found.")

    display_bucket_structure(table)
    print_performance_report(table, records)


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

    table, records = build_inventory()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_records(records)
        elif choice == "2":
            insert_medicine(table, records)
        elif choice == "3":
            search_medicine(table)
        elif choice == "4":
            delete_medicine(table, records)
        elif choice == "5":
            display_bucket_structure(table)
        elif choice == "6":
            print_performance_report(table, records)
        elif choice == "0":
            print("Thank you for using the Pharmacy Inventory System.")
            break
        else:
            print("Invalid choice. Please choose from 0 to 6.")


if __name__ == "__main__":
    main()
