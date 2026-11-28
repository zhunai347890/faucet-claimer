# faucet-claimer

**Testnet faucet claiming framework with scheduling and reporting.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## Overview
A small, auditable framework for organizing **testnet faucet** requests. It provides target configuration, scheduling, rate limiting and a JSON report. Actual HTTP adapters are left to the user so that each provider's terms of service can be reviewed explicitly.

## Features
- Target list in JSON with chain, provider and cooldown fields.
- Global delay and per-target cooldown to avoid abusive request rates.
- `DRY_RUN` enabled by default: no network requests until you opt in.
- JSON result log with timestamp, target and status.
- CLI with `--dry-run` / `--apply` switch.

## Quick start
```bash
git clone https://github.com/zhunai347890/faucet-claimer.git
cd faucet-claimer
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python src/claimer.py --targets examples/targets.json --dry-run
```

## Configuration
| Variable | Default | Meaning |
| --- | --- | --- |
| `DRY_RUN` | `true` | When true, no outbound requests are made |
| `DELAY_SECONDS` | `30` | Minimum delay between targets |
| `TARGETS_FILE` | `examples/targets.json` | Path to the target list |

## Safety
Faucet abuse is not supported. Use only faucets that explicitly allow automation, and respect their limits.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
