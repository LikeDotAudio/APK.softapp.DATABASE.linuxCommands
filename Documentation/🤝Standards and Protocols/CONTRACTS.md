# DATABASE.linuxCommands contracts

## Manifest

| Field | Value | Kept at |
|---|---|---|
| `id` / `name` | `LinuxTips` / `Linux Tips` | `display.json` |
| `group` / `subGroup` | `Utilities` / `Sound` | `display.json` |
| `app` | `APK:Softapps/DATABASE/DATABASE.linuxCommands/index.html` | `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py:118` |
| `requires` | no plugins, no services | `display.json` |

## App description

The page calls `APKSoftapp.describe(...)` (`index.html:623`) with the vendored client loaded at `index.html:621`.

## The check

`python3 check.py`: exit 0 = clean, exit 1 = a rule broken or a value drifted (`check.py:72`).

| Rule | Kept at |
|---|---|
| No command removes every container, prunes volumes, or kills port 1883 | `check.py:29-34` |
| Lines that start with `# NEVER` or `# docker volume prune` are warnings and are allowed | `check.py:50` |
| Each `data-source` file contains its `data-expect` literal | `check.py:56-70` |
| Marked values: broker port in `DATABUS.Broker.MQTT`, portal port in `DATABASE.server.SQL` | `index.html:337`, `index.html:376` |

## Names the page quotes

`Broker-Mosquitto` on `127.0.0.1:1883`, `wss://apk.local/mqtt`, Storage-Portal on `:8080`, the label `apk.audio.protected=true`, and the environment names `MQTT_HOST` / `MQTT_PORT`.
