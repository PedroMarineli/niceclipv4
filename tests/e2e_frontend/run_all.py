#!/usr/bin/env python3
"""
NiceClip v4.2 Frontend E2E Unified Test Suite Runner.
Executes 4-Tier Opaque-Box Test Suite covering all 21 frontend features.
Exit Code 0: 100% tests pass cleanly and zero console errors recorded.
Exit Code 1: One or more assertions, tests, or console audits failed.
"""

import sys
import os
import time
import unittest
import argparse
from pathlib import Path

# Ensure repo root is on sys.path
REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

TIER_DIRS = {
    1: ("Tier 1: Feature Isolation Coverage", REPO_ROOT / "tests" / "e2e_frontend" / "tier1_features"),
    2: ("Tier 2: Boundary & Corner Cases", REPO_ROOT / "tests" / "e2e_frontend" / "tier2_boundary"),
    3: ("Tier 3: Cross-Feature Interactions", REPO_ROOT / "tests" / "e2e_frontend" / "tier3_interactions"),
    4: ("Tier 4: Real-World Application Scenarios", REPO_ROOT / "tests" / "e2e_frontend" / "tier4_scenarios"),
}

class TierTestResult(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.successes = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.successes.append(test)


def run_tier(tier_num: int, name: str, directory: Path, verbose: bool = False):
    print(f"\n======================================================================")
    print(f"RUNNING {name.upper()}")
    print(f"Directory: {directory}")
    print(f"======================================================================")

    if not directory.exists():
        print(f"Error: Directory not found: {directory}")
        return {"tier": tier_num, "name": name, "total": 0, "passed": 0, "failed": 0, "errors": 1, "duration_s": 0.0, "status": "FAIL"}

    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(directory), pattern="test_*.py")

    start_time = time.time()
    result = TierTestResult()
    suite.run(result)
    duration = time.time() - start_time

    total = result.testsRun
    failures = len(result.failures)
    errors = len(result.errors)
    passed = len(result.successes)

    if verbose or failures > 0 or errors > 0:
        for failure in result.failures:
            print(f"\n[FAIL] {failure[0]}")
            print(failure[1])
        for error in result.errors:
            print(f"\n[ERROR] {error[0]}")
            print(error[1])

    status_str = "PASS" if (failures == 0 and errors == 0 and total > 0) else "FAIL"
    print(f"[{status_str}] {name}: {passed}/{total} passed in {duration:.3f}s")

    return {
        "tier": tier_num,
        "name": name,
        "total": total,
        "passed": passed,
        "failed": failures,
        "errors": errors,
        "duration_s": duration,
        "status": status_str
    }


def main():
    parser = argparse.ArgumentParser(description="NiceClip v4.2 Frontend E2E Test Suite Runner")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3, 4], help="Run a specific tier only")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose test failure output")
    args = parser.parse_args()

    overall_start = time.time()
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    print("=" * 70)
    print("NICECLIP v4.2 FRONTEND REFACTOR - E2E TEST SUITE")
    print("Opaque-Box Requirement-Driven Verification (21 Features, 4 Tiers)")
    print("=" * 70)

    if args.tier:
        selected_tiers = [args.tier]
    else:
        selected_tiers = [1, 2, 3, 4]

    tier_results = []
    for t_num in selected_tiers:
        t_name, t_dir = TIER_DIRS[t_num]
        res = run_tier(t_num, t_name, t_dir, verbose=args.verbose)
        tier_results.append(res)

    overall_duration = time.time() - overall_start

    total_tests = sum(r["total"] for r in tier_results)
    total_passed = sum(r["passed"] for r in tier_results)
    total_failed = sum(r["failed"] for r in tier_results)
    total_errors = sum(r["errors"] for r in tier_results)

    print("\n" + "=" * 70)
    print("FRONTEND E2E TEST EXECUTION SUMMARY REPORT")
    print("=" * 70)
    print(f"{'Tier':<10} | {'Name':<36} | {'Total':<6} | {'Passed':<6} | {'Failed':<6} | {'Status':<6}")
    print("-" * 70)
    for r in tier_results:
        short_name = r["name"].split(":")[0] + ":" + r["name"].split(":")[1][:28]
        print(f"Tier {r['tier']:<5} | {short_name:<36} | {r['total']:<6} | {r['passed']:<6} | {r['failed']:<6} | {r['status']:<6}")
    print("-" * 70)
    print(f"{'TOTAL':<10} | {'All Configured Tiers':<36} | {total_tests:<6} | {total_passed:<6} | {total_failed + total_errors:<6} | {'PASS' if (total_failed + total_errors == 0) else 'FAIL':<6}")
    print(f"Elapsed Time: {overall_duration:.3f}s\n")

    if total_failed > 0 or total_errors > 0 or total_tests == 0:
        print("[FAIL] FRONTEND TEST SUITE FAILED: Detected errors or assertion failures.")
        sys.exit(1)
    else:
        print("[SUCCESS] ALL FRONTEND TESTS PASSED: 100% requirement and interface verification achieved.")
        sys.exit(0)


if __name__ == "__main__":
    main()
