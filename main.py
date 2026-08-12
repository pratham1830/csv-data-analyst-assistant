"""
CSV Data Analyst Assistant

A Python data analytics engine that aggregates revenue, units sold, and product metrics
to answer natural language queries about CSV/tabular datasets.
"""

import sys
import argparse
import logging
from typing import List, Dict, Any

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("CSVDataAnalyst")


class DatasetAggregator:
    """Calculates summary statistics and metrics across tabular dataset records."""

    def __init__(self, records: List[Dict[str, Any]]):
        self.records = records

    def calculate_metrics(self) -> Dict[str, Any]:
        product_revenue: Dict[str, int] = {}
        total_revenue = 0
        total_units = 0

        for row in self.records:
            product = row["Product"]
            revenue = row["Revenue"] * row["Units"]
            product_revenue[product] = product_revenue.get(product, 0) + revenue
            total_revenue += revenue
            total_units += row["Units"]

        top_product = max(product_revenue, key=product_revenue.get) if product_revenue else None

        return {
            "total_revenue": total_revenue,
            "total_units": total_units,
            "product_revenue": product_revenue,
            "top_product": top_product
        }


class DataQueryEngine:
    """Answers natural language analytics queries based on computed dataset metrics."""

    def __init__(self, aggregator: DatasetAggregator):
        self.aggregator = aggregator

    def answer_query(self, query: str) -> str:
        metrics = self.aggregator.calculate_metrics()
        query_lower = query.lower()

        if "total" in query_lower:
            return (
                f"Total Revenue across all products is ${metrics['total_revenue']:,} "
                f"across {metrics['total_units']} total units sold."
            )
        elif "top" in query_lower or "best" in query_lower:
            top_rev = metrics["product_revenue"][metrics["top_product"]]
            return (
                f"The top-performing product by revenue is '{metrics['top_product']}' "
                f"generating ${top_rev:,} in sales."
            )
        else:
            breakdown = ", ".join(f"{k}: ${v:,}" for k, v in metrics["product_revenue"].items())
            return f"Product Revenue Breakdown -> {breakdown}"


def load_sample_sales_data() -> List[Dict[str, Any]]:
    return [
        {"Date": "2026-03-01", "Product": "MacBook Pro M4", "Category": "Hardware", "Revenue": 1999, "Units": 5},
        {"Date": "2026-03-02", "Product": "AI Software License", "Category": "Software", "Revenue": 499, "Units": 20},
        {"Date": "2026-03-05", "Product": "MacBook Pro M4", "Category": "Hardware", "Revenue": 1999, "Units": 8},
        {"Date": "2026-03-10", "Product": "Cloud GPU Credits", "Category": "Cloud", "Revenue": 1200, "Units": 10},
        {"Date": "2026-03-15", "Product": "AI Software License", "Category": "Software", "Revenue": 499, "Units": 15}
    ]


def parse_args():
    parser = argparse.ArgumentParser(description="CSV Data Analyst Assistant")
    parser.add_argument("--query", "-q", type=str, default="What is the top selling product by revenue?", help="Analytics query")
    return parser.parse_args()


def main():
    args = parse_args()
    records = load_sample_sales_data()
    aggregator = DatasetAggregator(records)
    engine = DataQueryEngine(aggregator)

    print("\n" + "=" * 55)
    print(" CSV DATA ANALYST ASSISTANT ")
    print("=" * 55)
    print(f"Query: {args.query}\n")
    print("Analysis Output:")
    print(f"  {engine.answer_query(args.query)}")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    main()
