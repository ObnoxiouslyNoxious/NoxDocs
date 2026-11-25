# PZ Log Viewer

PZ Log Viewer shows Project Zomboid client and server logs side by side, with errors, warnings and stack traces highlighted. It runs in the browser with nothing to install. A small Python program does the same for a server.

[:material-open-in-new: Open PZ Log Viewer](https://obnox.dev/PZ-LogViewer/){ .md-button .md-button--primary target="_blank" }

---

## Introduction

The viewer reads the newest client log (`*_DebugLog.txt`) and server log (`*_DebugLog-server.txt`) in the Zomboid `Logs` folder and follows them as they grow. Errors are highlighted in yellow and stack traces in red.

!!! info "Two Versions"
    - **Web version:** Runs from the page above. No Python and no server.
    - **Python version:** Runs a local server that reads the logs. It is aimed at dedicated server logs. The source is in the [PZ-LogViewer](https://github.com/ObnoxiouslyNoxious/PZ-LogViewer){target="_blank"} repository.

Everything is read on the same machine. Nothing is uploaded and no log is modified.

---

## Web Version

1. **Open the page.** Press **Choose Zomboid Logs Folder** and select `Zomboid\Logs`, or the `Zomboid` folder.
2. **Read the logs.** The newest client and server logs are found automatically and followed live.
3. **Return later.** The page remembers the folder. Press **Reconnect** once per browser session, or tick **Allow on every visit** in the browser prompt to skip it.

**Client File...** and **Server File...** point a panel at a specific file instead, such as `Console.txt`. **Forget** clears the remembered folder.

!!! note "Limits"
    - Live updates need a Chromium browser (Chrome, Edge, Brave or Opera). Firefox and Safari get a manual file loader without live updates.
    - Only the last 2 MB of each log is loaded on opening. The newest 30,000 lines stay on screen.
    - Only logs on the same machine, or on a mounted share, can be read.

---

## Python Version

Needs Python 3 and a web browser. No other packages are required.

1. **Download.** Clone or download the [PZ-LogViewer](https://github.com/ObnoxiouslyNoxious/PZ-LogViewer){target="_blank"} repository.
2. **Set the log folder.** Edit `config.json` and set `logsDir` to the Zomboid `Logs` folder.
3. **Start it.** Run `start.bat` on Windows, or `python server.py`.
4. **Open it.** Go to `http://127.0.0.1:8080` in a browser.

```json
{
    "version": "1.2.0",
    "logsDir": "SET_FILEPATH_HERE",
    "host": "127.0.0.1",
    "port": 8080
}
```

| Setting | Default | Meaning |
|:---|:---|:---|
| `version` | `1.2.0` | The Log Viewer version |
| `logsDir` | `SET_FILEPATH_HERE` | The path to the Zomboid `Logs` folder |
| `host` | `127.0.0.1` | The address the server listens on |
| `port` | `8080` | The port the server listens on |

The usual log folders are `C:\Users\<Name>\Zomboid\Logs` on Windows and `~/.zomboid/Logs` on Linux.

| Button | Action |
|:---|:---|
| **Auto** | Turns auto-refresh on or off. It refreshes every half second |
| **Refresh** | Reads the logs again |
| **STOP LOGGING** | Shuts down the Python server |

The server listens on `127.0.0.1` by default. Other devices on the network and the internet cannot reach it. Drag the divider between the panels to resize them.

---
