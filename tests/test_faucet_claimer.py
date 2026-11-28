"""Unit tests for the faucet integration framework."""
import json
import tempfile
import unittest
from pathlib import Path

from src.faucet_claimer import ClaimTarget, FaucetClaimer


class TestFaucetClaimer(unittest.TestCase):
    def test_dry_run_sends_no_request(self):
        claimer = FaucetClaimer(dry_run=True)
        result = claimer.claim(ClaimTarget("local-testnet", "11155111", "0x" + "0" * 40))
        self.assertEqual(result.status, "dry-run")
        self.assertIn("no request sent", result.detail)

    def test_load_targets_from_json(self):
        payload = [{"name": "demo", "chain": "11155111", "address": "0x" + "0" * 40}]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "targets.json"
            p.write_text(json.dumps(payload), encoding="utf-8")
            targets = FaucetClaimer().load_targets(str(p))
        self.assertEqual(len(targets), 1)
        self.assertEqual(targets[0].name, "demo")

    def test_run_collects_results(self):
        claimer = FaucetClaimer(dry_run=True, delay_seconds=0)
        target = ClaimTarget("demo", "11155111", "0x" + "0" * 40)
        results = claimer.run([target, target])
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r.status == "dry-run" for r in results))


if __name__ == "__main__":
    unittest.main()
