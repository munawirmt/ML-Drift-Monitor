import json
import time
from pathlib import Path
from monitor import monitor_batch

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def run_evaluation() -> None:
    with (DATA_DIR / "reference.json").open("r", encoding="utf-8") as f:
        ref_records = json.load(f)

    with (DATA_DIR / "batches.json").open("r", encoding="utf-8") as f:
        batches = json.load(f)

    passed = 0
    total = len(batches)
    total_ms = 0.0

    print("=== MODEL DRIFT & DATA QUALITY EVALUATION ===\n")

    for batch in batches:
        start = time.perf_counter()
        result = monitor_batch(ref_records, batch["records"])
        elapsed_ms = (time.perf_counter() - start) * 1000
        total_ms += elapsed_ms

        is_pass = result["status"] == batch["expected_status"]
        if is_pass:
            passed += 1

        tag = "PASS" if is_pass else "FAIL"
        print(f"[{tag}] {batch['id']} ({batch['name']}) | {elapsed_ms:.2f} ms")
        print(f"   Expected : {batch['expected_status']}")
        print(f"   Actual   : {result['status']}")
        if result["drifted_features"]:
            print(f"   Drifted  : {result['drifted_features']}")
        if result["quality_issues"]:
            print(f"   Quality  : {result['quality_issues']}")
        print()

    print("==============================================")
    print(f"Pass Rate   : {passed}/{total}")
    print(f"Avg Latency : {total_ms / max(1, total):.2f} ms")


if __name__ == "__main__":
    run_evaluation()