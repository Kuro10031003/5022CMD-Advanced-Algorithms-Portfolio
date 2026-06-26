# 5022CMD Advanced Algorithms Portfolio

This repository contains the Python source code for all three programming questions in the 5022CMD portfolio.

## Student Information

- **Name:** [Replace with your name]
- **Student ID:** [Replace with your student ID]
- **Module:** 5022CMD Advanced Algorithms
- **Assignment:** Portfolio
- **Due date:** 28 June 2026

## Repository Structure

```text
5022CMD_Portfolio_Code/
├── Question1/
│   ├── medicine.py
│   ├── linear_probing_hash_table.py
│   ├── pharmacy_inventory.py
│   └── output_demo.txt
├── Question2/
│   ├── transaction.py
│   ├── divide_and_conquer.py
│   ├── transaction_system.py
│   └── output_demo.txt
├── Question3/
│   ├── factorial_concurrency.py
│   └── output_demo.txt
├── SCREENSHOT_CHECKLIST.md
├── REPORT_WORKSHEET.md
└── VIVA_GUIDE.md
```

## Requirements

- Python 3.10 or later is recommended.
- No third-party libraries are required.

## How to Run Question 1

```bash
cd Question1
python pharmacy_inventory.py
```

Automatic evidence/demo output:

```bash
python pharmacy_inventory.py --demo
```

Question 1 includes:

- A `Medicine` entity class
- Linear-probing hash table using a fixed-size Python list of buckets
- Display, insert/update, search and delete functions
- Hash-table bucket view
- Search-performance comparison between the hash table and a one-dimensional list
- Dates in `DD/MM/YYYY` format

## How to Run Question 2

```bash
cd Question2
python transaction_system.py
```

Automatic evidence/demo output:

```bash
python transaction_system.py --demo
```

Question 2 includes:

- A `Transaction` entity class
- Recursive Merge Sort with clear divide, conquer and combine stages
- Binary Search and Linear Search
- Display, sort, search and insert menu functions
- Optional sorting by amount
- Recursive-call counter and recursion trace
- Time-complexity table and timing experiment
- Dates in `DD/MM/YYYY` format

## How to Run Question 3

```bash
cd Question3
python factorial_concurrency.py
```

To print the complete factorial values as well:

```bash
python factorial_concurrency.py --show-values
```

Question 3 includes:

- Iterative factorial function with `O(n)` algorithmic time complexity
- Three separate threads for `50!`, `100!` and `200!`
- Ten multithreaded rounds measured in nanoseconds
- Ten sequential rounds measured in nanoseconds
- Total, average, minimum and maximum time
- Automatic result verification and comparison

## Important Timing Note

Timing values depend on the processor, operating system, Python version and other programs running at the same time. Run the programs on the same computer used for the report screenshots. Do not replace your local measurements with the example text files.

## GitHub Submission Check

1. Replace the student-information placeholders above.
2. Upload the entire folder to one public or lecturer-accessible GitHub repository.
3. Open the repository in a private/incognito browser window to confirm that it is accessible.
4. Put the exact GitHub repository link on the report cover page.
5. Do not rename or remove files after taking screenshots unless the report is updated too.
