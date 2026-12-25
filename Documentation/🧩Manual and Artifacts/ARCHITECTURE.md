# Architecture — DATABASE.linuxCommands

← [Wiki home](../README.md)

## Using it

Open **Utilities › Sound › Linux Tips** in the desktop (the Softapps reader, `walk_project()` in `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py`, finds `index.html` next to `display.json` and opens it as a `web` app), or open `index.html` straight in a browser — it behaves the same. Type in the search box to narrow the cards; copy a command from a code block.

## What is in it

`index.html` (one file, ~650 lines, plus the vendored `apk-softapp` client that describes the app, `index.html:621`) in three sections:

1. **Example rig** — three cards of hard-coded values (host/kernel, network and MQTT, discovered nodes) under a "reads nothing live" notice.
2. **Emergency recovery** — six `.emergency-card`s: REISUB, PipeWire/ALSA reset, memory release, freeing a port holder (restarting, never killing, the broker), a Docker cleanup that spares Broker-Mosquitto and every named volume, interface reset.
3. **Tips** — thirteen `.tip-card`s (real-time limits, CPU governor, mDNS, MQTT subscribe, `/dev/snd` into Docker, ports, folder moves, broker/MariaDB restarts, Docker helpers, THIN file moves, KOMAND translation).

## How it works

The only code is `filterTips()` (bottom of the file), bound to the search box's `onkeyup`. It lower-cases the query, shows or hides every `.tip-card, .emergency-card` by a substring match on its text, and writes the tally to the screen-reader live region `#tipCount`.

## Files

| File | What |
|---|---|
| `index.html` | the whole app: markup, inline CSS, `filterTips()` |
| `check.py` | `python3 check.py` — fails on a card that would remove the broker or a volume, and on a `data-source`/`data-expect` rig value its compose file no longer contains (no dependencies) |
| `display.json` | the desktop catalogue entry (`id: LinuxTips`, group Utilities › Sound, `kind: web`, no requirements). No `topic`: the page has no bus connection. |
