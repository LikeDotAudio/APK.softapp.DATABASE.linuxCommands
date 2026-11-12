# Delivery — DATABASE.linuxCommands

← [Wiki home](../README.md)

**Nothing to build.** `index.html` is served as it is.

| Where it lands | How |
|---|---|
| **https://apk.audio/APK%3ASoftapps/DATABASE/DATABASE.linuxCommands/index.html** | the APK.audio monorepo's `.github/workflows/ci.yml` uploads the whole checkout over FTPS on every push to its `main`; this repo arrives there when the monorepo's submodule pointer is bumped (`.apk.scripts/deploy_all.py` pushes, bumps and triggers that run) |
| the rig, under `/APK:Softapps/…` | baked into the **WEB.Frontend-Assets** image (`PODS/POD.THIN/WEB.Frontend-Assets/Docker/Dockerfile` copies `PODS/POD.THIN/Softapps` to `/srv/www/Softapps`); after an edit, rebuild it with `up-stack.sh WEB.Frontend-Assets`. DATABASE.server.SQL no longer carries Softapps (PLAN-3421.01) and proxies `/APK:Softapps/` to that image. |

Remote: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.linuxCommands.git` (no workflow of its own).

**Tested:** `python3 check.py` (house rules + rig values against the compose files, exit 1 on drift), and `.apk.scripts/smoke.py` — pushed, and the live URL answers 200 ([SMOKE](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)).

**Not automated:** `check.py` runs by hand before push (the root CI verifies nothing on purpose); no test of `filterTips()`; no check that a command in a card still works; the image rebuild on the rig is by hand.

## Delivered from the 2026-10-30 audit

- **Recovery card 5 spares the broker and every volume** — `index.html` card 5 no longer says `docker rm -f $(docker ps -aq)` / `docker system prune -a --volumes -f`; it points at DockTor's `remove-dead-containers.sh` and `prune.sh`, gives the by-hand equivalent (`docker container prune --filter "label!=apk.audio.protected=true"`, image and builder prune, no volumes) and names the commands never to run. Card 4 no longer `kill -9`s the 1883 holder; it restarts Broker-Mosquitto. Verified: `python3 check.py` passes on the new page and fails (3 house-rule hits) on the previous `index.html`.
- **Rig values marked with their stack, drift checked** — the broker row (`DATABUS.Broker.MQTT` compose, `127.0.0.1:1883:1883`) and the portal row (was a wrong `localhost:8090`, now Storage-Portal `localhost:8080` from `DATABASE.server.SQL` compose) carry `data-source`/`data-expect`; `check.py` reads the compose files. Verified: `python3 check.py` → 2 values checked, OK.
- **Inert `topic` dropped** from `display.json` (nothing published or subscribed; the OsApi walker derives a launcher id when absent). The page stays a Softapps tile under Utilities › Sound, baked into WEB.Frontend-Assets (rebuild with `up-stack.sh WEB.Frontend-Assets` — not run here).
- **Inbound symlink removed upstream** — SCANALYZER.Like.audio dropped `02_DATABASES/DATABASE.linuxCommands` (S01, 2026-10-30); README and delivery table updated.

## Delivered 2026-11-11 – 2026-11-12

From this repository's own commits (the commit message is the record):

- vendor: apk-contracts web bundle refreshed from contracts/generated/web (report.ts: LogLine + ProblemRecord, System/Problems family) (`492bc31`)
- vendor/apk-softapp: re-vendored — every problem card is reported through the SDK (ROAD-3695 step 2) (`f5a563f`)
- vendor: apk-contracts web bundle refreshed from contracts/generated/web (five report codes, ROAD-3695; unit-gate, ROAD-3684) (`eb31d61`)
- re-vendor apk-contracts web bundle: contracts 2.4.0 retires APK.audio/Tests/{suite} (ROAD-3729) (`134fb71`)
- vendor: apk-contracts re-vendored (contracts gained the youtube_audio problem codes, root f013ba68a) (`38c4ac5`)
- vendor/apk-contracts: refresh to contracts/generated/web after ROAD-3759 (contracts split; CHAT_TOPIC origin note) (`e661db9`)
- vendor: apk-softapp / apk-table re-joined from their parts (one GENERATED banner line; ROAD-3762) (`1a955b0`)

## Releases
- **Released `2.0.0`, tag `v2.0.0`** (2026-11-01, ROAD-3452, the owner's V2) — no SDK pin; every manifest says 2.0.0; GitHub release `v2.0.0`.
