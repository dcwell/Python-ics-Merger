# 📅 ICS Event Merger

[![CI](https://github.com/dcwell/Python-ics-Merger/actions/workflows/ci.yml/badge.svg)](https://github.com/dcwell/Python-ics-Merger/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.2.1-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Privacy](https://img.shields.io/badge/privacy-100%25%20offline-brightgreen)

Leveraging Copilot with prompt enginnering to make a quick `.ics` merger.

A simple Python tool to merge multiple `.ics` calendar files into one or more combined files — perfect for importing into Google Calendar without duplicates.

I made this because I use a booking system for certain appointments that gave me single `.ics` file downloads rather than connecting to a calendar service directly. In order to bulk import events into Google Calendar (because there is no way to mass drop `.ics` files into GCal at this time...) I had to merge all the files into one, then GCal would do the bulk import.

> 🔒 **100% private — everything stays on your computer.** ICS Merger never connects to the
> internet: no uploads, no accounts, no tracking, no update checks, and it never asks for network
> access. It works with Wi-Fi turned off. Your calendars stay exactly where you put them.
> [Details and how it was verified →](#-privacy)

---

## 💾 Download the app (no technical knowledge needed)

No Python, no Terminal — just download, install, and double-click.

| Your computer | Download |
| --- | --- |
| 🍎 **Mac with Apple chip** (M1, M2, M3, M4, …) | [**ICS-Merger-macOS-AppleSilicon.dmg**](https://github.com/dcwell/Python-ics-Merger/releases/latest/download/ICS-Merger-macOS-AppleSilicon.dmg) |
| 🍎 **Mac with Intel chip** | [**ICS-Merger-macOS-Intel.dmg**](https://github.com/dcwell/Python-ics-Merger/releases/latest/download/ICS-Merger-macOS-Intel.dmg) |
| 🪟 **Windows 10 / 11** | [**ICS-Merger-Windows-Setup.exe**](https://github.com/dcwell/Python-ics-Merger/releases/latest/download/ICS-Merger-Windows-Setup.exe) |

> Not sure which Mac you have? Click the Apple menu  → **About This Mac** and look at
> **Chip** (Apple) or **Processor** (Intel). All versions are on the
> [Releases page](https://github.com/dcwell/Python-ics-Merger/releases).

**🍎 Mac**

1. Double-click the downloaded `.dmg` file.
2. Drag **ICS Merger** onto the **Applications** folder in the window that opens.
3. Open **Applications** and double-click **ICS Merger**.
4. **First time only:** macOS says it can't verify the app (it isn't from the App Store).
   Click **Done**, then open **System Settings → Privacy & Security**, scroll down to
   *"ICS Merger" was blocked…* and click **Open Anyway**. Enter your Mac password and
   click **Open**. After that it opens normally.

**🪟 Windows**

1. Double-click `ICS-Merger-Windows-Setup.exe`.
2. If you see *"Windows protected your PC"*, click **More info → Run anyway**
   (the app isn't code-signed).
3. Click **Next → Install → Finish** — no administrator password needed.
4. Start it any time from **Start menu → ICS Merger**.

**🖱️ Using it:** drag your `.ics` files (or a whole folder) into the window, click
**Merge ▶**, choose where to save, then [import the result into Google Calendar](#-importing-into-google-calendar).
🔒 Everything happens on your computer — no internet needed, nothing is uploaded ([Privacy](#-privacy)).

---

## ✅ Features

- 🔒 **Fully offline & private** — nothing ever leaves your computer, no network access needed
- 💻 **Double-click desktop app** for Mac and Windows — no Python needed
- 🖱️ **Drag-and-drop GUI** — drop a pile of `.ics` files in and click merge
- 📂 Merge all `.ics` files from a directory (CLI)
- 🧠 Smart deduplication (prevents duplicate events)
- 🔁 Safe to re-run (remembers already processed events)
- 📦 Automatically splits large outputs into smaller files
- 📍 Saves output to the directory you choose

---

## 🔒 Privacy

ICS Merger is **fully local**. Your calendar files are read and written on your own computer and
**nothing ever leaves it**.

- 🚫 **No internet connection, ever** — no uploads, no cloud processing, no update checks.
- 🙅 **No accounts, no sign-in, no tracking, no analytics, no ads.**
- 🛡️ **No network permissions needed** — the app never asks for network access and doesn't
  trigger firewall prompts, because it never opens a network connection.
- 📁 **Your files stay where you put them** — your original `.ics` files are only read, never
  changed. The merged files and the small duplicate-tracking file (`seen_events.json`) are saved
  only in the folder you choose.

The only time you need the internet is to download the app. Importing the merged file into
Google Calendar is a separate step you do yourself, in your browser.

**How this is verified:** the source code contains no networking code at all (the merge engine
uses only Python's file handling and the [`icalendar`](https://pypi.org/project/icalendar/)
parser). The packaged Mac app was also tested with macOS **blocking all network access** for it —
it opened and merged calendars normally (while a control download under the same block failed).
Check it yourself: turn off Wi-Fi and use the app — it works exactly the same.

---

## 📦 Installation (run from source)

> 💡 Just want to use it? Get the [desktop app](#-download-the-app-no-technical-knowledge-needed)
> instead — this section is for running the Python code directly.

> 🟢 **New to Python?** Just follow **Option A** below — copy each command into the
> **Terminal** app and press Enter, one line at a time. You don't need to know any
> Python to use this tool.

### Before you start

You need **Python 3.9 or newer**. Check what you have:

```bash
python3 --version
```

- If it prints something like `Python 3.12.4`, you're good to go.
- If it says *command not found*, install Python from
  [python.org/downloads](https://www.python.org/downloads/) (Mac users with
  [Homebrew](https://brew.sh) can run `brew install python` instead).

> 💻 **Opening the Terminal:** on macOS, press `Cmd + Space`, type `Terminal`, and press Enter.

### Option A — step by step (recommended)

These commands make a self-contained copy of the tool, so nothing else on your
computer is affected. Run them **one at a time, in order**:

```bash
# 1. Download the project and move into its folder
git clone https://github.com/dcwell/Python-ics-Merger.git
cd Python-ics-Merger

# 2. Create a "virtual environment" — a private sandbox for this tool's parts
python3 -m venv .venv

# 3. Turn the sandbox on  (you'll see "(.venv)" appear in your prompt)
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\Activate.ps1     # Windows (PowerShell)

# 4. Install the tool into the sandbox
pip install ".[gui]"
```

Done — the `ics-merger` command is now ready (jump to **Usage** below).

> 📦 **No `git`?** On the GitHub page, click the green **Code** button →
> **Download ZIP**, unzip it, then start from step 2 inside the unzipped folder.

> 🔁 **Coming back later?** In a new Terminal you don't reinstall — just `cd` back
> into the project folder and run `source .venv/bin/activate` again to switch the
> sandbox on. Run `deactivate` to switch it off; delete the `.venv` folder to
> remove everything.

> ⚠️ **Two things that trip people up:**
> - Keep the quotes: `pip install ".[gui]"` (some shells misread a bare `[ ]`).
> - Run it **inside the folder that contains `pyproject.toml`** — check with `ls pyproject.toml`.

### Option B — pipx (optional, more convenient long-term)

*Skip this if you already did Option A.* Once you're comfortable, [pipx](https://pipx.pypa.io/)
installs the `ics-merger` command so it works from any folder — no sandbox to switch
on each time:

```bash
cd Python-ics-Merger
pipx install ".[gui]"
```

### About the GUI extra

The `[gui]` extra pulls in [`tkinterdnd2`](https://pypi.org/project/tkinterdnd2/)
for true drag-and-drop; without it the GUI falls back to a native file picker.

> 🍎 Tkinter ships with most Python installs. On Homebrew Python you may need to
> add it — install the package matching your Python version, e.g.
> `brew install python-tk@3.14`.

---

## 🚀 Usage

### Step 1 — know your run command

What you type depends on how you installed it (from **Installation** above):

| If you installed with…        | …run the tool with    | Reminder                                          |
| ----------------------------- | --------------------- | ------------------------------------------------- |
| **Option A** — venv + pip     | `ics-merger`          | Activate the venv first: `source .venv/bin/activate` |
| **Option B** — pipx           | `ics-merger`          | Works from any folder                             |
| **No install** — from a clone | `python ICS_Merger.py`| Run from the project folder (dependencies must be installed) |

> `python -m ics_merger` is an equivalent alternative anywhere the package is installed.

### Step 2 — choose GUI or command line

The **argument** decides what happens — and it's the same for whichever command you picked above.

**🖥️ GUI (drag-and-drop)** — run it with **no argument**:

```bash
ics-merger
```

A window opens; drag `.ics` files (or whole folders) in, click **Merge ▶**, and pick
an output folder. (The GUI needs Tkinter — see Installation. Without `tkinterdnd2`
it falls back to a native file picker.)

**⌨️ Command line** — give it a **folder path**:

```bash
ics-merger /path/to/folder
```

Every `.ics` file in that folder is merged, with the output written to the same folder.

> Using the no-install launcher instead? Swap `ics-merger` for `python ICS_Merger.py`
> in the two examples above (e.g. `python ICS_Merger.py /path/to/folder`).

---

## 📁 Output

Merged files and the dedup cache are written **into the same input directory**:

```text
my_calendars/
├── calendar1.ics          # your original files (left untouched)
├── calendar2.ics
├── merged_events_1.ics    # combined output (up to 500 events each)
├── merged_events_2.ics
└── seen_events.json       # cache of processed events (enables safe re-runs)
```

---

## 🗂️ Project Structure

```text
Python-ics-Merger/
├── ICS_Merger.py              # no-install launcher (delegates to the package)
├── pyproject.toml             # packaging, dependencies, console script, tooling
├── src/
│   └── ics_merger/
│       ├── __init__.py        # package metadata (__version__)
│       ├── __main__.py        # enables `python -m ics_merger`
│       ├── cli.py             # entry-point logic (main)
│       ├── merger.py          # core engine — scanning, dedup cache, chunking
│       └── gui.py             # drag-and-drop window (+ file-picker fallback)
├── packaging/
│   ├── build.py               # builds the desktop app + installer for this OS
│   ├── app_entry.py           # desktop app entry point (+ --self-test mode)
│   ├── ics_merger.spec        # PyInstaller recipe for the .app / .exe
│   ├── windows/installer.iss  # Inno Setup script for the Windows installer
│   ├── make_icons.py          # draws the app icon (icons/ is generated)
│   └── RELEASE_NOTES.md       # install steps shown on every GitHub Release
├── tests/
│   └── test_merger.py         # pytest unit tests
├── .github/workflows/
│   ├── ci.yml                 # CI: ruff lint + pytest matrix
│   └── release.yml            # builds, tests and publishes the installers
├── LICENSE
└── README.md
```

---

## 🧠 How It Works

1. Every `.ics` file in the directory is scanned for events (`VEVENT`).
2. Each event gets a signature built from its **UID, start, end, and summary**.
3. Signatures are checked against `seen_events.json`; duplicates are skipped.
4. New events are written to `merged_events_*.ics` files, split into chunks of
   up to **500 events** (configurable via `CHUNK_SIZE` in `src/ics_merger/merger.py`).
5. The cache is updated so re-running never re-adds the same events.

> 💡 To force a clean re-merge, delete `seen_events.json` and the generated
> `merged_events_*.ics` files, then run the tool again.

---

## 📥 Importing into Google Calendar

1. Open [Google Calendar](https://calendar.google.com) on the web.
2. Go to **Settings ⚙️ → Import & Export**.
3. Under **Import**, select a `merged_events_*.ics` file.
4. Choose the destination calendar and click **Import**.
5. Repeat for each `merged_events_*.ics` file if more than one was created.

---

## 📝 Notes

- Your original `.ics` files are never modified or deleted.
- In CLI mode, output and the cache go to the input directory; in GUI mode you pick the output folder.
- Adjust `CHUNK_SIZE` in `src/ics_merger/merger.py` to change events-per-file.

---

## 🛠️ Troubleshooting

**`ModuleNotFoundError: No module named 'icalendar'`**
Your virtual environment isn't active (or your editor is running a different
Python). Activate it with `source .venv/bin/activate`, then confirm with
`which python` — the path should be inside `.venv`. In VS Code, run
**Python: Select Interpreter** from the Command Palette and choose the `.venv`.

**`Directory '.[gui]' is not installable. Neither 'setup.py' nor 'pyproject.toml' found.`**
You're running `pip` from the wrong folder. `cd` into the directory that contains
`pyproject.toml` (check with `ls pyproject.toml`), then re-run the install.

**The GUI won't open / `No module named '_tkinter'`**
Tkinter isn't bundled with your Python build. On macOS Homebrew Python, install
the package matching your Python version (e.g. `brew install python-tk@3.14`),
then try again. Command-line mode works without Tkinter.

---

## 🧪 Development

Set up an editable install with the dev tools (pytest + ruff):

```bash
pip install -e ".[dev]"
```

Run the test suite and linter:

```bash
pytest
ruff check .
```

Continuous integration (GitHub Actions) runs the same checks across Python 3.9,
3.11, and 3.12 on every push and pull request — see
[`.github/workflows/ci.yml`](.github/workflows/ci.yml).

### 📦 Building the desktop apps

The installers are built by [PyInstaller](https://pyinstaller.org/) (the app) plus
a `.dmg` on macOS or [Inno Setup 6](https://jrsoftware.org/isinfo.php) on Windows.
Each OS builds its own installer:

```bash
pip install ".[app]"
python packaging/build.py --test   # builds into dist/, then self-tests the installer
```

`--test` mounts the `.dmg` (or silently installs and uninstalls the Windows setup) and
runs the app's `--self-test` mode, which loads the drag-and-drop library and merges
sample calendars. To redraw the icon: `pip install pillow && python packaging/make_icons.py`.

You normally don't build by hand: pushing a version tag runs
[`.github/workflows/release.yml`](.github/workflows/release.yml), which builds and
self-tests all three installers (Mac Apple Silicon, Mac Intel, Windows) and publishes
them on a GitHub Release. Running that workflow manually from the **Actions** tab
builds and tests without publishing.

> The apps are not code-signed (that needs a paid Apple Developer account and a Windows
> code-signing certificate), which is why first launch shows the one-time warnings
> described in [Download the app](#-download-the-app-no-technical-knowledge-needed).

---

## 🏷️ Versioning

This project follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`):

- **MAJOR** — incompatible or breaking changes
- **MINOR** — new features, backward compatible
- **PATCH** — bug fixes, backward compatible

The version is single-sourced from `__version__` in `src/ics_merger/__init__.py`
(read automatically by `pyproject.toml`). When releasing a new version, bump that
value, add a row to the changelog below, update the badge, and tag the release:

```bash
git tag -a v1.2.0 -m "v1.2.0"
git push origin v1.2.0
```

> 💡 Pushing a tag automatically builds the Mac and Windows installers and publishes
> them as a **GitHub Release** under the repository's **Releases** section.

### 📜 Changelog

| Version | Date       | Changes                                                                     |
| ------- | ---------- | --------------------------------------------------------------------------- |
| 1.2.1   | 2026-12-06 | Emphasize privacy: the app window, README and release notes state that everything runs offline and nothing leaves your computer. |
| 1.2.0   | 2026-12-06 | Add double-click desktop apps: Mac `.dmg` (Apple Silicon + Intel) and Windows installer, built, self-tested and published by a release workflow; new app icon; drop-zone text now readable in macOS Dark Mode. |
| 1.1.0   | 2026-06-21 | Add drag-and-drop GUI; adopt a `src/` package layout with `pyproject.toml` packaging, an `ics-merger` console script, pytest tests, and GitHub Actions CI. |
| 1.0.0   | 2026-06-21 | Initial release: directory merge, dedup cache, and chunked output.          |

---

## 📄 License

Released under the [MIT License](LICENSE).
