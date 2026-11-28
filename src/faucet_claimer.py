"""Testnet faucet claiming framework (safe skeleton)."""
from __future__ import annotations

import argparse
import json
import time
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class ClaimTarget:
    name: str
    chain: str
    address: str
    cooldown_minutes: int = 1440


@dataclass
class ClaimResult:
    target: str
    status: str
    detail: str
    timestamp: str


class FaucetClaimer:
    def __init__(self, delay_seconds: int = 30, dry_run: bool = True):
        self.delay_seconds = delay_seconds
        self.dry_run = dry_run
        self.results: list[ClaimResult] = []

    def load_targets(self, path: str) -> list[ClaimTarget]:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        return [ClaimTarget(**item) for item in raw]

    def claim(self, target: ClaimTarget) -> ClaimResult:
        # Adapter placeholder: implement per provider, after reviewing its ToS.
        if self.dry_run:
            return ClaimResult(target.name, "dry-run", "no request sent", time.strftime("%Y-%m-%dT%H:%M:%S"))
        return ClaimResult(target.name, "skipped", "no provider adapter configured", time.strftime("%Y-%m-%dT%H:%M:%S"))

    def run(self, targets: list[ClaimTarget]) -> list[ClaimResult]:
        for target in targets:
            self.results.append(self.claim(target))
            if self.delay_seconds:
                time.sleep(min(self.delay_seconds, 1))
        return self.results


def main() -> None:
    parser = argparse.ArgumentParser(description="Testnet faucet claim framework")
    parser.add_argument("--targets", default="examples/targets.json")
    parser.add_argument("--apply", action="store_true", help="disable dry-run (requires your own adapter)")
    args = parser.parse_args()

    claimer = FaucetClaimer(dry_run=not args.apply)
    if not args.targets or not Path(args.targets).exists():
        print("No target file. See examples/targets.json")
        return
    results = claimer.run(claimer.load_targets(args.targets))
    print(json.dumps([asdict(r) for r in results], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
