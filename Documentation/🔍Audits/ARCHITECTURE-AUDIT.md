# 🔍 Architecture audit — DATABASE.linuxCommands (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
"Linux Tips": a single static cheat-sheet page for the host under a low-latency audio rig — 13 tip cards, 6 recovery cards, 3 hard-coded "example rig" cards, one inline search filter. One 626-line `index.html` (inline CSS + one function), no dependencies, no network. Sampled: every tracked file.

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| Softapp launcher | `display.json` (`id: LinuxTips`, `Utilities` › `Sound`, `class: artifact`, `requires: {plugins: [], services: []}`) | Published Language (manifest) |
| (documents) Broker-Mosquitto, PipeWire, MariaDB, Docker | prose and shell snippets only | Reference content, no runtime link |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 3 | Fully self-contained; no request leaves the page. |
| Boundary Integrity | 3 | No libraries, no API. |
| Duplication Control | 3 | The rig ports on the top cards carry `data-source`/`data-expect` and `check.py` checks them against the compose files (delivered, see DELIVERY). |
| Testing & Contracts | 3 | `python3 check.py` fails on any card that would remove the protected broker or a volume (delivered, see DELIVERY). |
| Change management | 3 | Content-only; `display.json` declares no live dependency and no topic, matching the page's "reads nothing live" banner. |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good — honest static page.** [`display.json`](../../display.json) says READ-ONLY and that the metric cards are reference values; the page carries the same banner (`index.html:284`).
2. **Smoke page present** — [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md).

Delivered items were removed from this page; see [🌍Publishing/DELIVERY.md](../%F0%9F%8C%8DPublishing/DELIVERY.md#delivered-from-the-2026-10-30-audit).
