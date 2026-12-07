"""Entry point for the packaged desktop app (macOS .app / Windows .exe).

Double-clicking the app opens the drag-and-drop window. Two extra modes exist
for automation:

    "ICS Merger" <directory>                 merge every .ics file in <directory>
    "ICS Merger" --self-test <report.json>   verify the bundle works, then exit

The self-test is what the release workflow runs on every installer before it is
published: it loads Tk and the tkdnd drag-and-drop library, then merges two
sample calendars and checks the result. A windowed app has no console, so the
outcome is written to ``report.json`` as well as the exit code.
"""

import json
import os
import sys
import tempfile
import traceback

SAMPLE = """BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//self-test//
BEGIN:VEVENT
UID:{uid}
DTSTART:20260101T100000Z
DTEND:20260101T110000Z
SUMMARY:{summary}
END:VEVENT
END:VCALENDAR
"""


def self_test(report_path):
    """Exercise the bundled GUI toolkit and merge engine; return an exit code."""
    report = {"ok": False, "steps": []}
    try:
        from ics_merger import __version__
        from ics_merger.merger import merge_ics_files

        report["version"] = __version__

        from tkinterdnd2 import TkinterDnD

        root = TkinterDnD.Tk()
        root.withdraw()
        report["tk"] = root.tk.call("info", "patchlevel")
        report["tkdnd"] = root.tk.call("package", "present", "tkdnd")
        root.destroy()
        report["steps"].append("gui")

        with tempfile.TemporaryDirectory() as tmp:
            files = []
            for name, uid in (("a.ics", "a@test"), ("b.ics", "b@test"), ("c.ics", "a@test")):
                path = os.path.join(tmp, name)
                with open(path, "w") as f:
                    f.write(SAMPLE.format(uid=uid, summary=f"Event {uid}"))
                files.append(path)
            out = os.path.join(tmp, "out")
            os.mkdir(out)
            added = merge_ics_files(files, out)
            if added != 2 or not os.path.exists(os.path.join(out, "merged_events_1.ics")):
                raise RuntimeError(f"merge produced {added} events, expected 2")
        report["steps"].append("merge")
        report["ok"] = True
    except Exception:
        report["error"] = traceback.format_exc()

    if report_path:
        with open(report_path, "w") as f:
            json.dump(report, f, indent=2)
    return 0 if report["ok"] else 1


def main():
    # Older macOS versions pass a "-psn_..." process id when launched from Finder.
    args = [a for a in sys.argv[1:] if not a.startswith("-psn_")]
    if args and args[0] == "--self-test":
        return self_test(args[1] if len(args) > 1 else None)

    from ics_merger.cli import main as cli_main

    return cli_main(args)


if __name__ == "__main__":
    sys.exit(main())
