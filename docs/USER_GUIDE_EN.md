# mDOWN user guide

Version 1.1.5 · macOS 15 or later (Apple Silicon) · DESKTOP MAC TOOLKIT · MIT license

mDOWN downloads video and audio from the menu bar. Its engine, yt-dlp, updates without rebuilding the app. The interface is available in French, English, Spanish and Italian.

## Installation

1. Download the latest archive from [GitHub](https://github.com/starbudweiser/mDOWN/releases) and put mDOWN in your Applications folder.
2. Open mDOWN. An arrow appears in the menu bar and the window shows up.
3. Wait until the engine card reads “Up to date”. Deno and ffmpeg are added if missing.

Closing the window does not quit the app. To quit, use the menu bar menu (⌘Q).

## The window

![mDOWN main window](img/main-en.png)

On the left: engine state, platforms, channel, the “Check now” button, today's totals, destination folder and copied link detection. On the right: link field, video or audio, quality, format and the queue.

## Downloading

- Paste a link and press Return or “Download”, or drop it on the window. Several links separated by spaces go in together.
- Menu bar menu: “Download copied link”.
- With detection on, the copied address fills the empty field when you return to mDOWN.
- Video: Best, 2160p, 1440p, 1080p, 720p or 480p (a ceiling), as MP4 or MKV. Audio: M4A or MP3.
- A playlist lands in a folder named after it. A video link that also carries a list gets the video only.
- Each row can be paused, resumed or cancelled. Right-click: “Remove from list”.
- Files go to Movies, mDOWN folder, by default. The “Change” button picks another folder.
- 2 downloads at a time by default (1 to 4). The list keeps the last 40 finished ones. An interrupted download starts again at the next launch.

Only download content you are allowed to keep a copy of.

## From the browser

### Extension (Brave, Chrome, Edge, Chromium, Vivaldi)

1. Settings, “Browser extension”, “Set up”.
2. On the extensions page, turn on developer mode, click “Load unpacked” and choose “mDOWN Extension” in Documents. No code to type.

![Extension panel](img/popup-en.png)

The right-click menu offers “Download with mDOWN” and “Download audio with mDOWN”.

### Safari and others

Settings, bookmarklet row, “Copy”, then create a bookmark with that address. `mdown://download?url=…` links also take `mode`, `quality` and `format`.

## Engine and platforms

mDOWN checks every day. A new version is compared with its SHA-256 sum, run, then tested on reference videos. If a platform that worked stops answering, the old version returns. The Nightly channel gets fixes earlier.

Labels: “Working”, “Not working”, “Account needed” (Vimeo, TikTok, X with no result) and “Not tested”.

A failed download is retried at most twice. Private, removed, members-only or copyright-blocked videos are not retried.

## Settings

![mDOWN settings](img/settings-en.png)

- Simultaneous downloads.
- Browser cookies, for videos that need an account. Safari needs Full Disk Access.
- Copied link detection.
- Automatic engine and app updates. The app checks the signature and waits for downloads to finish.
- wCLAUDE session, optional, to test account platforms.
- Open at login.
- Folders allowed for agents, extension and bookmarklet.

## Agents (MCP)

```bash
claude mcp add mdown -s user -- "/Applications/mDOWN.app/Contents/MacOS/mDOWN" --mcp
```

Tools: `download_media`, `get_download`, `list_downloads`, `cancel_download`, `list_allowed_folders`, `request_folder_access`, `engine_status`, `update_engine`.

An agent writes to the download folder, to Movies/mDOWN and to folders you added. Any other folder waits for your approval, in the menu bar menu or in Settings. System, Library, hidden folders and the root of your home folder are always refused.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| A site stopped working | “Check now”, Nightly channel if needed |
| The engine will not install | Check the connection, then “Check now” |
| Video needs an account | Pick your browser's cookies |
| The extension does not respond | Open mDOWN, run “Set up” again |

App data: `~/Library/Application Support/mDOWN`.
