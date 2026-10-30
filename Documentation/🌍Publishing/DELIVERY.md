# Delivery — DATABASE.linuxCommands

← [Wiki home](../README.md)

**Nothing to build.** `index.html` is served as it is.

| Where it lands | How |
|---|---|
| **https://apk.audio/APK%3ASoftapps/DATABASE/DATABASE.linuxCommands/index.html** | the APK.audio monorepo's `.github/workflows/ci.yml` uploads the whole checkout over FTPS on every push to its `main`; this repo arrives there when the monorepo's submodule pointer is bumped (`.apk.scripts/deploy_all.py` pushes, bumps and triggers that run) |
| the rig, under `/APK:Softapps/…` | baked into the **WEB.Frontend-Assets** image (`PODS/POD.THIN/WEB.Frontend-Assets/Docker/Dockerfile` copies `PODS/POD.THIN/Softapps` to `/srv/www/Softapps`); after an edit, rebuild it with `up-stack.sh WEB.Frontend-Assets`. DATABASE.server.SQL no longer carries Softapps (PLAN-3421.01) and proxies `/APK:Softapps/` to that image. |
| the Scanalyzer | through the symlink `SCANALYZER.Like.audio/02_DATABASES/DATABASE.linuxCommands` |

Remote: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.linuxCommands.git` (no workflow of its own).

**Tested:** only by `.apk.scripts/smoke.py` — pushed, and the live URL answers 200 ([SMOKE](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)).

**Not automated:** no test of the page's content or of `filterTips()`; no check that a command in a card still works; the image rebuild on the rig is by hand.
