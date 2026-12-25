# DATABASE.linuxCommands manual

## Purpose

This page is a cheat sheet for a Linux host that runs audio. It gives recovery commands and tips. It does not run a command.

## Before you start

- You need a web browser.
- You need a terminal on the Linux host where you use the commands.
- Some commands need `sudo` rights.

## Install and start

1. Open `index.html` in a browser.
2. Alternatively, open **Utilities**, then **Sound**, then **Linux Tips** in the APK.audio operating system.

## Operate

1. Type a word in the search box. The page hides the cards that do not contain the word.
2. Read the number of cards that match.
3. Select a command in a code block.
4. Copy the command.
5. Read the full command in the terminal.
6. Run the command only if you understand it.

WARNING: Recovery commands can stop audio, stop the network or drop caches. A wrong command on a live rig stops the show.

CAUTION: Do not remove Broker-Mosquitto. Do not delete Docker volumes. The volumes keep the rig state.

## Screen

The page has three parts.

- The example rig cards show fixed reference values. They do not show a live reading.
- The six recovery cards are on a red background.
- The thirteen tip cards follow.

![Six emergency recovery cards of the Linux Tips page](../📸Shots/recovery-cards.png)

## Troubleshooting

| Problem | Cause | Action |
|---|---|---|
| A card disappears | The search box hides it. | Clear the search box. |
| The values do not match your host | The top cards are an example. | Run the command on your host to get the value. |
| `check.py` fails on a house rule | A command removes the broker or a volume. | Change the card. |
| `check.py` fails on a rig value | A compose file changed a port. | Change the value on the page. |

## Limits

- The page reads nothing live and has no bus connection.
- The page applies to one rig only. Check interface names such as `enp12s0` before you use them.
