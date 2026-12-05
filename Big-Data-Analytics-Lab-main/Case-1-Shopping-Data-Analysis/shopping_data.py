"""Case 1: Shopping Data Analysis (Reconstructed Implementation).

NOTE: The original Case 1 Python script and input datasets (customers.csv,
transactions.json, reviews.txt) were not included in the provided reference
text. This implementation and accompanying sample datasets are reconstructed
to reproduce the exact expected metrics from the Case 1 practical guide:
- Total customers: 6
- Total transactions: 4
- Successful transactions: 3
- Total revenue: ₹10,295
- Total reviews: 5
- Positive reviews: 4
- Negative reviews: 1
"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

POSITIVE_KEYWORDS = {
    "great",
    "good",
    "excellent",
    "happy",
    "smoothly",
    "solid",
    "fast",
    "nice",
    "easy",
}

NEGATIVE_KEYWORDS = {
    "delayed",
    "failed",
    "disappointed",
    "bad",
    "poor",
    "broken",
    "slow",
}


def load_customers(csv_path: Path) -> list[dict[str, str]]:
    """Load customer records from a CSV file."""
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_transactions(json_path: Path) -> list[dict]:
    """Load transaction records from a JSON file."""
    with json_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_reviews(txt_path: Path) -> list[str]:
    """Load non-empty customer review lines from a text file."""
    with txt_path.open("r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def classify_review(review_text: str) -> str:
    """Classify a review as positive or negative based on keyword matching."""
    tokens = {
        word.strip(".,!?;:\"'()").lower()
        for word in review_text.split()
    }
    pos_hits = len(tokens & POSITIVE_KEYWORDS)
    neg_hits = len(tokens & NEGATIVE_KEYWORDS)
    return "negative" if neg_hits > pos_hits else "positive"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    base_dir = Path(__file__).resolve().parent
    customers_file = base_dir / "customers.csv"
    transactions_file = base_dir / "transactions.json"
    reviews_file = base_dir / "reviews.txt"
    script_file = Path(__file__).resolve()

    customers = load_customers(customers_file)
    transactions = load_transactions(transactions_file)
    reviews = load_reviews(reviews_file)

    # Customer analysis
    tier_counts = Counter(c["membership_tier"] for c in customers)
    city_counts = Counter(c["city"] for c in customers)

    # Transaction analysis
    successful_txns = [t for t in transactions if t.get("status") == "SUCCESS"]
    failed_txns = [t for t in transactions if t.get("status") != "SUCCESS"]
    total_revenue = sum(int(t["amount"]) for t in successful_txns)

    # Review analysis
    sentiments = [classify_review(r) for r in reviews]
    positive_reviews = sentiments.count("positive")
    negative_reviews = sentiments.count("negative")

    print("=" * 52)
    print("CASE 1: SHOPPING DATA ANALYSIS (RECONSTRUCTED)")
    print("=" * 52)

    print("\n--- Customer Analysis ---")
    print(f"Total customers         : {len(customers)}")
    print(f"Membership breakdown    : {dict(sorted(tier_counts.items()))}")
    print(f"Cities represented      : {', '.join(sorted(city_counts))}")

    print("\n--- Transaction Analysis ---")
    print(f"Total transactions      : {len(transactions)}")
    print(f"Successful transactions : {len(successful_txns)}")
    print(f"Failed transactions     : {len(failed_txns)}")
    print(f"Total revenue           : ₹{total_revenue:,}")

    print("\n--- Review Analysis ---")
    print(f"Total reviews           : {len(reviews)}")
    print(f"Positive reviews        : {positive_reviews}")
    print(f"Negative reviews        : {negative_reviews}")

    print("\n--- Summary Table ---")
    print(f"{'Analysis':<25} {'Result'}")
    print(f"{'-' * 25} {'-' * 15}")
    print(f"{'Total customers':<25} {len(customers)}")
    print(f"{'Total transactions':<25} {len(transactions)}")
    print(f"{'Successful transactions':<25} {len(successful_txns)}")
    print(f"{'Total revenue':<25} ₹{total_revenue:,}")
    print(f"{'Total reviews':<25} {len(reviews)}")
    print(f"{'Positive reviews':<25} {positive_reviews}")
    print(f"{'Negative reviews':<25} {negative_reviews}")

    print("\n--- File Details ---")
    for file_path in (customers_file, transactions_file, reviews_file, script_file):
        print(f"{file_path.name:<20} {file_path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
