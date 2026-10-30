# Principles — DATABASE.linuxCommands

The rules this one page keeps, each with the place in `index.html` that keeps it. Ecosystem rules are cited, not copied: [Refusal over fabrication](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Doctrine/readme.Refusal%20over%20fabrication.md), [Soft Apps golden rules](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Soft%20Apps/goldenrule.md).

← [Wiki home](../README.md)

| Principle | Kept by | Where it breaks |
|---|---|---|
| **A reference value is labelled as one.** The top cards are a worked example, not a reading, and the page says so before the first card. | the comment and `<p class="not-live">` above the grid (lines 282–288) | — |
| **No status badge on a page that reads nothing.** The MQTT card once showed a green "ONLINE & SYNCED"; it now shows the `mosquitto_sub` command that would tell you. | MQTT card, "Check the bus yourself" row (lines 343–347) | The other three badges (`PREEMPT_RT / Low-Latency`, `AES70 / NMOS / mDNS`, `ALSA / PipeWire DSP`) are coloured like states, though they name specs, not readings |
| **Read-only.** No `fetch`, WebSocket or MQTT client; every command is text for a person to copy. | the only script is `filterTips()` (lines 607–621) | — |
| **Say what a filter found, including nothing.** | `filterTips()` writes "N of M cards match" to the `role="status"` live region `#tipCount` (line 453, lines 619–620) | — |
| **One file, no build.** Inline CSS and script, no dependencies. | `index.html` is the whole app | — |
| **The local broker first.** | — | Tip 4 and Tip 5 point `mosquitto_sub` and `MQTT_BROKER_URL` at the public `test.mosquitto.org`, not the rig's own Broker-Mosquitto |
