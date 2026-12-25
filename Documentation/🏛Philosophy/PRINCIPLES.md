# Principles — DATABASE.linuxCommands

The rules this one page keeps, each with the place in `index.html` that keeps it. Ecosystem rules are cited, not copied: [Refusal over fabrication](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Doctrine/readme.Refusal%20over%20fabrication.md), [Soft Apps golden rules](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Soft%20Apps/goldenrule.md).

← [Wiki home](../README.md)

| Principle | Kept by | Where it breaks |
|---|---|---|
| **A reference value is labelled as one.** The top cards are a worked example, not a reading, and the page says so before the first card. | the comment and `<p class="not-live">` above the grid (lines 282–288) | — |
| **No status badge on a page that reads nothing.** The MQTT card once showed a green "ONLINE & SYNCED"; it now shows the `mosquitto_sub` command that would tell you. | MQTT card, "Check the bus yourself" row (lines 343–347) | The other three badges (`PREEMPT_RT / Low-Latency`, `AES70 / NMOS / mDNS`, `ALSA / PipeWire DSP`) are coloured like states, though they name specs, not readings |
| **Read-only.** No `fetch`, WebSocket or MQTT client; every command is text for a person to copy. | the only script is `filterTips()` (lines 609–623) | — |
| **Say what a filter found, including nothing.** | `filterTips()` writes "N of M cards match" to the `role="status"` live region `#tipCount` (line 453, lines 621–622) | — |
| **One file, no build.** Inline CSS and script; the one script file it loads is the vendored `apk-softapp` client (`index.html:621`). | `index.html` is the whole app | — |
| **The local broker first.** Every broker the page names is the rig's own Broker-Mosquitto (loopback `127.0.0.1:1883`, browsers through `wss://apk.local/mqtt`), never a public test broker; Tip 5 sets `MQTT_HOST`/`MQTT_PORT`, the names the agents read. | MQTT card (lines 335–342), Tip 4 (line 488), Tip 5 (lines 496–498), Tip 9 (`docker restart Broker-Mosquitto`) | — |
| **Recovery never touches the broker or a volume.** Broker-Mosquitto is protected (DockTor `ensure_broker`, label `apk.audio.protected=true`) and five named volumes hold the rig's state; no card may remove every container, prune with `--volumes`, `docker volume prune`, or kill the 1883 holder. Recovery card 5 points at DockTor's own sweeps (`remove-dead-containers.sh`, `prune.sh`); card 4 restarts the broker instead of killing its port. | recovery cards 4 and 5; `check.py` fails on any of those commands | — |
| **A rig value names its source.** A port quoted from a stack carries `data-source` (the compose file) and `data-expect` (the literal it must contain), and `check.py` reads the compose file, so a moved port fails the check instead of drifting on the page. | MQTT card broker row, Storage-Portal row | Only the top-card values are marked; ports in tip prose are examples |
