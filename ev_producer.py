"""Read the electric vehicle CSV file and send every row to a Kafka topic as JSON.

Usage:
    python ev_producer.py
"""
import argparse
import csv
import json
from pathlib import Path

from kafka import KafkaProducer

BROKER = "localhost:9092"
TOPIC = "electric_cars"
CSV_FILE = Path.home() / "pyspark" / "input" / "Electric_Vehicle_Population_Data.csv"


def main():
    parser = argparse.ArgumentParser(description="Send the electric cars CSV to Kafka")
    parser.add_argument("--file", type=Path, default=CSV_FILE)
    parser.add_argument("--topic", default=TOPIC)
    args = parser.parse_args()

    producer = KafkaProducer(
        bootstrap_servers=BROKER,
        value_serializer=lambda row: json.dumps(row).encode("utf-8"),
        linger_ms=50,  # wait a moment to group messages together, which is faster
    )

    results = []
    with open(args.file, encoding="utf-8-sig", newline="") as f:
        # DictReader turns each line into a dictionary: {"City": "Seattle", ...}
        for row in csv.DictReader(f):
            results.append(producer.send(args.topic, value=row))
            if len(results) % 25000 == 0:
                print(f"{len(results):,} rows read...")

    producer.flush()
    for result in results:
        result.get(timeout=30)  # raises an error if Kafka did not accept the row
    producer.close()
    print(f"Done: {len(results):,} rows sent to topic '{args.topic}'")


if __name__ == "__main__":
    main()
