#!/usr/bin/env python3
"""
Dedicated runner for Tier 5: Adversarial Coverage Hardening.
Executes all white-box adversarial stress tests covering edge cases in all microservices.
"""

import sys
import unittest
import time
from pathlib import Path

TIER5_DIR = Path(__file__).resolve().parent
REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

def main():
    print("=" * 70)
    print("RUNNING TIER 5: ADVERSARIAL COVERAGE HARDENING")
    print(f"Directory: {TIER5_DIR}")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(TIER5_DIR), pattern="test_adv*.py")

    start_time = time.time()
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    duration = time.time() - start_time

    total = result.testsRun
    failures = len(result.failures)
    errors = len(result.errors)
    passed = total - failures - errors

    status_str = "PASS" if (failures == 0 and errors == 0) else "FAIL"
    print("\n" + "=" * 70)
    print(f"[{status_str}] Tier 5: Adversarial Coverage Hardening: {passed}/{total} passed in {duration:.3f}s")
    print("=" * 70)

    if failures > 0 or errors > 0:
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    main()
