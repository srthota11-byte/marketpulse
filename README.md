# MarketPulse

MarketPulse is a local platform for explainable financial market anomaly detection. It uses statistical time-series analysis to surface unusual price and volume activity, preserves the evidence behind each alert, and places corporate disclosures alongside market events. The offline demo runs the full application on synthetic data.

[![MarketPulse anomaly scanner showing synthetic data](docs/media/scanner.png)](docs/demo-gallery.md)

## What you can do

- **Scan for unusual activity.** Rank and filter momentum, price spikes, volume surges, and reversals. Inspect the measurements, thresholds, and timestamps behind each alert.
- **Investigate a security.** Move from the scanner or radar to candlestick and volume charts, original alert evidence, latest observations, and a persistent event timeline.
- **Review potential catalysts.** Browse SEC filing metadata and classification reasons. See when a disclosure was published or accepted, when MarketPulse received it, and how it relates in time to an alert.
- **Set up a local workspace.** Maintain watchlists, configure alert rules, and test notifications. Authorized operators can run a bounded polling recorder with freshness and coverage diagnostics.
- **Compare detectors.** Replay observations through explicit information cutoffs and review detector results at comparable alert budgets.

Unusual activity can be easy to spot after the fact. The harder questions are what evidence was available when the alert fired, whether it survived a restart, and what a later correction changed. MarketPulse keeps those distinctions visible from ingestion through the browser.

## Quick start

From the repository root, use Python 3.12.16, uv 0.13.10, and Node.js 26.13.1 with npm 11.20.0. Dependency installation requires network access or a populated package cache. The demo itself runs offline on CPU and needs no account, credentials, or external dataset.

```sh
uv sync --locked --python 3.12.16
npm --prefix frontend ci
npm --prefix frontend run build
uv run --offline --locked marketpulse demo
```

Open the terminal at [127.0.0.1:8765](http://127.0.0.1:8765). Start in **Anomaly scanner**, select a row, and open **Stock investigation** or its event timeline. The app identifies synthetic observations and fictional disclosures. Press Ctrl+C in the terminal to stop it. Choose `--port 8766` if the default port is occupied.

By default, the demo reuses `local/marketpulse-demo/demo.sqlite3`, including any watchlist and notification edits. To start from the same seeded scenarios with fresh settings, run against a new file.

```sh
uv run --offline --locked marketpulse demo --db local/marketpulse-demo/fresh.sqlite3
```

[Demo walkthrough](docs/demo-walkthrough.md) · [Synthetic screenshot gallery](docs/demo-gallery.md)

## How it works

| Layer | Implementation |
| --- | --- |
| Acquisition | Python adapters normalize provider observations. A bounded recorder handles polling, completed bars, retries, overlap, and receipt times. |
| Evidence | SQLite stores observation revisions, alert evidence, event transitions, local workspace state, and disclosure metadata. |
| Analysis | Causal rolling features feed versioned statistical rules. The intraday research suite compares positive return, relative volume, combined return and volume, a directional rule, EWMA confirmation, and CUSUM persistence. |
| Context | Versioned rules classify filing metadata and permitted text. Dated security identity and availability timestamps determine which records appear with an anomaly. This context leaves the original score and evidence intact. |
| Interface | FastAPI serves typed local endpoints and the React/TypeScript build. Lightweight Charts renders price and volume in the Hallmark Console interface. |

Trailing features use earlier eligible observations. Replay selects data versions available at its stated cutoff. Evaluation builds forward price-event labels independently, calibrates thresholds on an earlier validation period, and compares early, timely, and late detections on a later holdout. The public demo contains fixed-seed synthetic comparisons. Private retrospective results and provider data remain in the owner's local workspace. The locked 20-session prospective study remains a separate milestone with zero qualifying sessions.

[Schematic and design decisions](docs/architecture.md) · [Local trust boundaries](docs/threat-model.md)

## Performance and verification

On an Apple M4, the synthetic recorder processed 28,003 input rows at 22,994 rows/s. Across 29 successful batches, median processing was 39.74 ms and p95 was 62.32 ms. A separate localhost test measured 5.86 ms median for the scanner API with catalyst context. These measurements cover synthetic data and local processing. [Benchmark conditions and reproduction](docs/performance.md)

The CI workflow defines locked installation, lint, tests, builds, an offline smoke test, and security checks. The performance report identifies the data and conditions for each measurement. [Performance](docs/performance.md) · [CI workflow](.github/workflows/verify.yml)

```sh
uv run --offline --locked ruff check
uv run --offline --locked ruff format --check
uv run --offline --locked pytest -q
npm --prefix frontend run lint
npm --prefix frontend test
npm --prefix frontend run build
uv build --no-sources
```

## Data boundaries and next steps

MarketPulse is a local research and monitoring tool. Its anomaly scores rank statistical evidence. IEX covers a single venue, and sparse observations, corporate actions, missing identity history, and historical availability assumptions can affect conclusions. Filing classification can remain uncertain or omit context, and a timing association alone cannot identify the cause of a move.

The service binds to loopback for a trusted single-user machine. It has no public multi-user hosting or account isolation. Market credentials, account permissions, acquired data, and private research stay in ignored local files. The publication demo uses project-generated data. Third-party dependencies and assets retain their own terms. Lightweight Charts is attributed to TradingView, and the interface uses Host Grotesk, Atkinson Hyperlegible Mono, and Lucide icons. Selection of a MarketPulse source-code license is pending owner approval. [Security policy](SECURITY.md) · [Data permissions and attribution](docs/security-and-licensing.md)

Next work is to verify a bounded authorized forward session and collect the locked prospective sample. Further provider expansion and any machine learning experiments depend on data rights and suitable evaluation evidence. [Publication procedure](docs/publication.md)
