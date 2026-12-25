# DATABASE.linuxCommands

> 🐧 **Linux Tips** — a one-page cheat sheet for the Linux host under a low-latency audio rig.
>
> 📚 **Wiki:** [Documentation/README.md](Documentation/README.md) — principles, architecture, delivery.

---

## 🧩 Architectural Role
* **Family**: DATABASE — reference content; no service, no data feed
* **Category**: Utilities › Sound (`group` / `subGroup` in `display.json`)
* **Pipeline Stage**: none (`subGroup: "Sound"` names no stage)

---

## ⚙️ Repository Overview

One page, `index.html` — inline CSS and one inline filter function, no build. It loads only the
vendored `vendor/apk-softapp` client, which holds its app description. It holds:

- **Three "example rig" cards** at the top (host/kernel, network and MQTT, discovered nodes).
  Every value is hard-coded markup, and the page says so above them: *"Reference values from
  one example rig — this page reads nothing live."* The live-telemetry pane that once sat
  under them was removed (PLAN-124.01, comment in `index.html`).
- **Six emergency recovery cards** — REISUB reboot, PipeWire/ALSA reset, memory release, freeing
  a held port, a Docker cleanup that spares the broker and every volume, resetting a stuck interface.
- **Thirteen tip cards** — real-time scheduling, CPU governor, mDNS, MQTT subscribe, `/dev/snd`
  into Docker, listening ports, folder moves, restarting the broker and MariaDB, Docker helpers,
  moving a THIN file, KOMAND model-to-control translation.
- **A search box.** `filterTips()` hides tip and recovery cards whose text does not contain the
  query and writes the tally ("N of 19 cards match …") to a live region, so an empty result is
  announced rather than silent.

---

## 🚀 Usage & Integration
* **Web Portal Entry**: `Softapps/DATABASE/DATABASE.linuxCommands/index.html` — `display.json`
  (`id: LinuxTips`, "Linux Tips"); the Softapps reader (`walk_project()` in
  `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py`) finds `index.html` and opens it as a `web` app.
  Opening the file directly in a browser works the same.
* **Remote Repository**: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.linuxCommands.git`
* No `topic`: the page has no bus connection.
* **Check:** `python3 check.py` — no card may remove Broker-Mosquitto or a named volume, and the
  marked rig values must still be in their compose files.
* The Scanalyzer's `02_DATABASES/` symlinks into this family were removed on 2026-10-30 (SCANALYZER.Like.audio), so nothing reaches this folder by file path.

---

## 🏛 Philosophy

- **Refusal over fabrication.** A reference value is labelled as one: the "not live"
  notice and the PLAN-124.01 comment in `index.html` exist because a hard-coded pane was once
  read as telemetry. No card carries a status badge: where the MQTT card once showed a green
  "ONLINE & SYNCED", it now shows the `mosquitto_sub` command that would tell you.
- **Read-only.** The page runs nothing and connects to nothing; every command is text for a
  person to copy (`index.html`, no `fetch`/WebSocket/MQTT code).
- **Say what a filter found.** The search announces its count, including zero
  (`filterTips()`, `index.html`).

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 2/2 since 2026-10-30 12:51 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->

## Manual, contracts, character, ideas

- [Manual](Documentation/🧩Manual%20and%20Artifacts/MANUAL.md) (Simplified Technical English)
- [Contracts](Documentation/🤝Standards%20and%20Protocols/CONTRACTS.md)
- [Character](Documentation/🏛Philosophy/CHARACTER.md)
- [Development ideas](Documentation/💡Notes%20and%20Ideas/DEVELOPMENT-IDEAS.md)
