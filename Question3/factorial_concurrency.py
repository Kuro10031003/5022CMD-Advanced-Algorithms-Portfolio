"""
Question 3 - Concurrent Factorial Experiment
Compares Python multithreading with sequential execution for 50!, 100! and 200!.
"""

from __future__ import annotations

import argparse
import statistics
import threading
import time
from typing import Callable


FACTORIAL_INPUTS = (50, 100, 200)
ROUNDS = 10


def calculate_factorial(number: int) -> int:
    """
    Calculate number! iteratively.

    The loop executes number - 1 times, so the number of loop operations grows
    linearly with number. Therefore, the algorithmic time complexity is O(n).
    """
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")

    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def factorial_worker(
    number: int,
    results: dict[int, int],
    lock: threading.Lock,
) -> None:
    """Thread target: calculate one factorial and store the result safely."""
    factorial_value = calculate_factorial(number)
    with lock:
        results[number] = factorial_value


def run_threaded_round() -> tuple[int, dict[int, int]]:
    """
    Run one multithreaded round.

    Total elapsed time is measured from immediately before the first thread is
    started until immediately after the final thread has completed (join).
    """
    results: dict[int, int] = {}
    lock = threading.Lock()
    threads = [
        threading.Thread(
            target=factorial_worker,
            args=(number, results, lock),
            name=f"Factorial-{number}",
        )
        for number in FACTORIAL_INPUTS
    ]

    start_time = time.perf_counter_ns()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.perf_counter_ns()

    return end_time - start_time, results


def run_sequential_round() -> tuple[int, dict[int, int]]:
    """Calculate the same three factorials without multithreading."""
    results: dict[int, int] = {}

    start_time = time.perf_counter_ns()
    for number in FACTORIAL_INPUTS:
        results[number] = calculate_factorial(number)
    end_time = time.perf_counter_ns()

    return end_time - start_time, results


def verify_results(
    threaded_results: dict[int, int],
    sequential_results: dict[int, int],
) -> None:
    if threaded_results != sequential_results:
        raise RuntimeError("Threaded and sequential factorial results do not match.")


def run_experiment(
    runner: Callable[[], tuple[int, dict[int, int]]],
    label: str,
) -> tuple[list[int], dict[int, int]]:
    times: list[int] = []
    final_results: dict[int, int] = {}

    print(f"\n{label}")
    print("-" * 54)
    print(f"{'Round':<8} {'Elapsed Time (nanoseconds)':>30}")
    print("-" * 54)

    for round_number in range(1, ROUNDS + 1):
        elapsed_time, results = runner()
        times.append(elapsed_time)
        final_results = results
        print(f"{round_number:<8} {elapsed_time:>30,}")

    print("-" * 54)
    print(f"Total time   : {sum(times):>30,} ns")
    print(f"Average time : {statistics.mean(times):>30,.0f} ns")
    print(f"Minimum time : {min(times):>30,} ns")
    print(f"Maximum time : {max(times):>30,} ns")

    return times, final_results


def print_result_summary(results: dict[int, int], show_values: bool) -> None:
    print("\nFACTORIAL RESULT VERIFICATION")
    print("-" * 54)
    for number in FACTORIAL_INPUTS:
        factorial_text = str(results[number])
        print(f"{number:>3}! contains {len(factorial_text):>3} digits.")
        if show_values:
            print(f"{number}! = {factorial_text}")


def print_comparison(threaded_times: list[int], sequential_times: list[int]) -> None:
    threaded_average = statistics.mean(threaded_times)
    sequential_average = statistics.mean(sequential_times)
    difference = threaded_average - sequential_average

    print("\nFINAL COMPARISON")
    print("-" * 62)
    print(f"Average multithreaded time : {threaded_average:>18,.0f} ns")
    print(f"Average sequential time    : {sequential_average:>18,.0f} ns")

    if threaded_average < sequential_average:
        percentage = (sequential_average - threaded_average) / sequential_average * 100
        print(f"Multithreading was faster by approximately {percentage:.2f}% in this run.")
    else:
        percentage = difference / sequential_average * 100
        print(f"Multithreading was slower by approximately {percentage:.2f}% in this run.")

    print(
        "Interpretation: these factorial calculations are CPU-bound Python work. "
        "CPython threads share the Global Interpreter Lock (GIL), and thread "
        "creation/scheduling adds overhead, so threads normally do not reduce "
        "the elapsed time for this experiment."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--show-values",
        action="store_true",
        help="Display the complete factorial numbers as well as their digit counts.",
    )
    args = parser.parse_args()

    print("QUESTION 3: FACTORIAL CONCURRENCY EXPERIMENT")
    print("Inputs: 50!, 100! and 200!")
    print("Testing rounds: 10")
    print("Timing unit: nanoseconds using time.perf_counter_ns()")

    threaded_times, threaded_results = run_experiment(
        run_threaded_round,
        "A. MULTITHREADED EXECUTION (THREE THREADS)",
    )
    sequential_times, sequential_results = run_experiment(
        run_sequential_round,
        "B. SEQUENTIAL EXECUTION (NO THREADS)",
    )

    verify_results(threaded_results, sequential_results)
    print_result_summary(threaded_results, args.show_values)
    print_comparison(threaded_times, sequential_times)


if __name__ == "__main__":
    main()
