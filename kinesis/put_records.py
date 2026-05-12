import boto3
import json
import os
import random
import uuid
from datetime import datetime, timezone

STREAM_NAME = 'demo-stream'
REGION      = 'us-east-1'

kinesis = boto3.client("kinesis", region_name=REGION)

NAMES   = ["Alice", "Bob", "Carol", "Dave", "Eve", "Frank", "Grace", "Heidi", "Ivan", "Judy"]
DOMAINS = ["example.com", "mail.com", "test.org", "demo.io"]


def make_record() -> dict:
    name  = random.choice(NAMES)
    email = f"{name.lower()}.{random.randint(1, 999)}@{random.choice(DOMAINS)}"
    return {
        "user_id":   str(uuid.uuid4()),
        "name":      name,
        "email":     email,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    }


def main():
    count   = int(os.environ.get("RECORD_COUNT", 10))
    records = [make_record() for _ in range(count)]

    response = kinesis.put_records(
        StreamName=STREAM_NAME,
        Records=[
            {
                "Data": json.dumps(r).encode("utf-8"),
                "PartitionKey": r["user_id"],
            }
            for r in records
        ],
    )

    print(f"전송: {len(records)} / 실패: {response['FailedRecordCount']}")
    for r in records:
        print(f"  → {r['user_id']} | {r['name']:<6} | {r['email']:<35} | {r['timestamp']}")


if __name__ == "__main__":
    main()
