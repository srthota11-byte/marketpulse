# MarketPulse

MarketPulse is a local, explainable financial market intelligence platform. It combines statistical anomaly detection, supervised market monitoring, corporate disclosure context, and quantitative research. The application lets you trace a finding from the scanner to original observations, feature contributions, and the event timeline.

[![MarketPulse anomaly scanner showing synthetic data](docs/media/scanner.png)](docs/demo-gallery.md)

## Quick start

Use Python 3.12.16, uv 0.13.10, and Node.js 26.13.1 with npm 11.20.0. Installation needs a package cache or network access. The offline application demo runs on CPU with generated data and requires no provider account or credentials.

```sh
uv sync --locked --python 3.12.16
npm --prefix frontend ci --ignore-scripts
npm --prefix frontend run build
uv run --offline --locked marketpulse demo
```

Open [the local terminal](http://127.0.0.1:8765). Select an alert in **Anomaly scanner** and open **Stock investigation** to see its evidence alongside the chart. The synthetic label identifies fictional observations and disclosures. Press Ctrl+C in the terminal to stop the demo.

The default demo database is `local/marketpulse-demo/demo.sqlite3`. It retains watchlist and inbox changes between runs. For a clean demo, use a new database filename. Use a different port if another service occupies the default port.

```sh
uv run --offline --locked marketpulse demo --db local/marketpulse-demo/fresh.sqlite3 --port 8766
```

[Demo walkthrough](docs/demo-walkthrough.md) · [Synthetic screenshots](docs/demo-gallery.md)

## Workspaces

| Workspace | What you can inspect |
| --- | --- |
| Market intelligence | Market overview, anomaly scanner, stock investigation, radar, event lifecycle, and corporate disclosure context. |
| Quantitative research | Historical evaluation, detector comparisons, dataset coverage, replay history, and private Strategy Lab reports. Strategy Lab includes execution sensitivity, benchmark comparisons, and Movement Intelligence. |
| Operations | Watchlists, local notifications, recorder health, freshness, coverage, and feature readiness. |

Anomaly scores summarize statistical evidence such as price moves, unusual volume, volatility, and momentum. Alert details show the contributing features, timestamps, and known evidence gaps. Dated security matching and availability rules govern which disclosures appear with an alert. Later disclosure context leaves the original detection evidence intact.

Strategy Lab opens local reports for cost and delay scenarios, equity and drawdown, chronological splits, and rejected candidates. Generate the integrated synthetic example from the [offline walkthrough](docs/demo-walkthrough.md#explore-marketpulse-with-synthetic-data), then select **Quantitative research → Research → Strategy Lab → Open report** and choose the generated file. Movement Intelligence compares direction-neutral future-move labels, alert budgets, baselines, and lead times. These are research views. The operational scanner and notifications use the statistical detection pipeline.

## Architecture

| Layer | Implementation |
| --- | --- |
| Acquisition and operations | Python adapters validate complete, exchange-aligned observations. Supervised polling preserves actual receipt times and supports bounded retries, warm-up, recovery, and close reconciliation. |
| Persistence and replay | SQLite stores original versions, revisions, alert evidence, event transitions, and inbox state. Replay selects versions available at each declared cutoff. |
| Statistical detection | Trailing returns, same-slot relative volume, volatility, and market context feed versioned rules. Forward labels are built separately for evaluation. |
| Research | Chronological splits, matched baselines, bounded cohort-wide budgets, and grouped uncertainty support comparison. The simulator accounts for overlapping positions, capital, fees, and entry delay. |
| Application | FastAPI serves typed local endpoints and the React and TypeScript interface. Lightweight Charts renders price and volume in the Hallmark Console. |

[Architecture](docs/architecture.md) · [Strategy evaluation](docs/strategy-lab.md) · [Movement research](docs/movement-intelligence.md)

## Operating and troubleshooting

Live monitoring requires an authorized account and a separate local settings file, database, and request budget. Use the operator guide for the market calendar, warm-up requirements, detached supervision, recovery, shutdown, and post-close reporting. Before expanding coverage, complete the required full-session reliability qualification. The locked prospective study has a separate protocol and database.

| Symptom | Check |
| --- | --- |
| Browser cannot open the demo | Confirm the terminal is running and use the loopback port shown there. Rebuild the frontend after changing branches. |
| Feature or score is unavailable | Check the series, receipt freshness, completed bars, and feature readiness. Same-slot relative volume needs prior matching observations. |
| Recorder looks active but data is stale | Inspect last successful receipt, request budget, provider status, and sleep or network interruptions. Check the post-close report for gaps. |
| Strategy Lab rejects a report | Select a supported local JSON export. Keep real archives and credentials separate from the demo files. |

[Daily monitoring and historical warm-up](docs/daily-monitoring.md) · [Local storage](docs/local-storage.md)

## Verification

```sh
uv run --offline --locked ruff check .
uv run --offline --locked ruff format --check .
uv run --offline --locked pytest -q
npm --prefix frontend run lint
npm --prefix frontend run typecheck
npm --prefix frontend test
npm --prefix frontend run build
uv run --offline --locked python scripts/smoke_demo.py
uv build --no-sources
```

The [CI workflow](.github/workflows/verify.yml) defines locked installation, vulnerability scans, secret scans, and source-snapshot checks. The [performance guide](docs/performance.md) gives the workloads and reproduction commands for synthetic benchmarks.

## Evidence, security, and data use

IEX observations represent one venue. Bar prices provide execution proxies, and simulated outcomes depend on entry assumptions, overlap, and transaction costs. Historical replays can use modeled availability. Missing bars and unverified identity or corporate-action histories limit interpretation. Time-aligned disclosure context can support investigation, while causation remains unverified. The research workspace retains unfavorable results, abstentions, and incomplete outcomes.

Run the service on loopback for a trusted local user. Credentials, account permissions, archived observations, alerts, and private experiment files belong in ignored local storage. The publication demo uses generated fixtures. Provider authorization for private review, public distribution, and training must be checked separately. The source-code licensing decision remains with the owner. Third-party components retain their terms, including Lightweight Charts by TradingView, Host Grotesk, Atkinson Hyperlegible Mono, and Lucide.

[Security policy](SECURITY.md) · [Local threat model](docs/threat-model.md) · [Data permissions and attribution](docs/security-and-licensing.md) · [Publication procedure](docs/publication.md)
