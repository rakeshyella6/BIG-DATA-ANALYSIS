# Case 1: Shopping Data Analysis

> **Implementation Notice:** The original `shopping_data.py` source file and original data files (`customers.csv`, `transactions.json`, `reviews.txt`) were not included in the Case 1 reference text. All source code and sample datasets in this folder have been **reconstructed** to match the exact expected output metrics specified in the practical guide.

## 1. Aim
To ingest and analyze multi-format retail shopping datasets—structured customer records (CSV), semi-structured order transactions (JSON), and unstructured customer feedback (TXT)—using Python, and summarize key business metrics.

## 2. Technologies Used
- **Language:** Python 3
- **Standard Libraries:** `csv`, `json`, `collections.Counter`, `pathlib`
- **Data Formats:** CSV, JSON, Plain Text (`.txt`)

## 3. Description
This practical demonstrates processing heterogeneous e-commerce data files in Python:
- Parses structured customer demographics and membership tiers from `customers.csv`.
- Evaluates transaction outcomes (`SUCCESS` vs. `FAILED`) and calculates total realized revenue from `transactions.json`.
- Performs keyword-based sentiment classification (positive vs. negative) on customer feedback lines from `reviews.txt`.
- Displays summary statistics and file size details.

## 4. Dataset Information
All three input files are **reconstructed** sample datasets calibrated to produce the reference metrics:

| File | Format | Records | Description |
| :--- | :--- | :---: | :--- |
| `customers.csv` | CSV (Structured) | 6 | Customer ID, name, city, membership tier, and email |
| `transactions.json` | JSON (Semi-structured) | 4 | 3 `SUCCESS` transactions (`4500 + 3295 + 2500 = 10295`) and 1 `FAILED` transaction |
| `reviews.txt` | Text (Unstructured) | 5 | 4 positive customer reviews and 1 negative review |

## 5. Source Code Files
- `shopping_data.py` *(Reconstructed)* — Reads `customers.csv`, `transactions.json`, and `reviews.txt`, computes customer, transaction, and review analytics, and prints the summary table and file sizes.

## 6. Step-by-Step Execution Commands

1. Navigate to the Case 1 directory:
   ```bash
   cd ~/BDA/Case1
   # Or from the repository root:
   cd Case-1-Shopping-Data-Analysis
   ```

2. Run the Python program:
   ```bash
   python3 shopping_data.py
   ```

3. Verify the files in the directory:
   ```bash
   ls -l
   ```
   Expected files: `customers.csv`, `transactions.json`, `reviews.txt`, `shopping_data.py`.

## 7. Expected Output

| Analysis | Expected Result |
| :--- | :--- |
| Total customers | `6` |
| Total transactions | `4` |
| Successful transactions | `3` |
| Total revenue | `₹10,295` |
| Total reviews | `5` |
| Positive reviews | `4` |
| Negative reviews | `1` |

## 8. Result
The reconstructed Python script (`shopping_data.py`) successfully processes the CSV, JSON, and TXT shopping datasets and produces all expected customer, transaction, revenue (`₹10,295`), and review sentiment metrics.
