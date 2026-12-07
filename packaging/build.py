"""Build the ICS Merger desktop app and its installer for the current OS.

    pip install ".[app]"
    python packaging/build.py            # build the app + installer into dist/
    python packaging/build.py --test     # ...then run the bundled self-test

macOS   -> dist/ICS-Merger-macOS-<AppleSilicon|Intel>.dmg
Windows -> dist/ICS-Merger-Windows-Setup.exe (needs Inno Setup 6)

File names carry no version so README links to releases/latest/download/<name> never break.
"""

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIST = os.path.join(ROOT, "dist")
WORK = os.path.join(ROOT, "build", "pyinstaller")
APP_NAME = "ICS Merger"


def version():
    with open(os.path.join(ROOT, "src", "ics_merger", "__init__.py")) as f:
        return re.search(r'__version__\s*=\s*"([^"]+)"', f.read()).group(1)


def run(cmd, **kw):
    print("+", " ".join(f'"{c}"' if " " in c else c for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def pyinstaller():
    run([
        sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
        "--distpath", DIST, "--workpath", WORK, os.path.join(HERE, "ics_merger.spec"),
    ])


def self_test(executable):
    """Run the app's --self-test mode and fail loudly if anything is broken."""
    with tempfile.TemporaryDirectory() as tmp:
        report_path = os.path.join(tmp, "report.json")
        proc = subprocess.run([executable, "--self-test", report_path], timeout=120)
        if not os.path.exists(report_path):
            sys.exit(f"Self-test wrote no report (exit code {proc.returncode})")
        with open(report_path) as f:
            report = json.load(f)
    print(json.dumps(report, indent=2))
    if proc.returncode != 0 or not report.get("ok"):
        sys.exit("Self-test FAILED")
    print(f"Self-test PASSED: {executable}")


def build_macos(test):
    pyinstaller()
    app = os.path.join(DIST, f"{APP_NAME}.app")
    arch = "AppleSilicon" if platform.machine() == "arm64" else "Intel"
    dmg = os.path.join(DIST, f"ICS-Merger-macOS-{arch}.dmg")

    with tempfile.TemporaryDirectory() as stage:
        shutil.copytree(app, os.path.join(stage, f"{APP_NAME}.app"), symlinks=True)
        os.symlink("/Applications", os.path.join(stage, "Applications"))
        if os.path.exists(dmg):
            os.remove(dmg)
        run([
            "hdiutil", "create", "-volname", APP_NAME, "-srcfolder", stage,
            "-fs", "HFS+", "-format", "UDZO", "-ov", dmg,
        ])
    print(f"Built {dmg}")

    if test:
        mount = tempfile.mkdtemp()
        run(["hdiutil", "attach", dmg, "-nobrowse", "-readonly", "-mountpoint", mount])
        try:
            self_test(os.path.join(mount, f"{APP_NAME}.app", "Contents", "MacOS", APP_NAME))
        finally:
            run(["hdiutil", "detach", mount])
    return dmg


def find_iscc():
    found = shutil.which("iscc")
    if found:
        return found
    for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles")):
        if base:
            path = os.path.join(base, "Inno Setup 6", "ISCC.exe")
            if os.path.exists(path):
                return path
    sys.exit("Inno Setup 6 not found. Install it from https://jrsoftware.org/isinfo.php")


def build_windows(test):
    pyinstaller()
    run([
        find_iscc(),
        f"/DAppVersion={version()}",
        f"/DSourceDir={os.path.join(DIST, APP_NAME)}",
        f"/DOutputDir={DIST}",
        f"/DIconFile={os.path.join(HERE, 'icons', 'icon.ico')}",
        os.path.join(HERE, "windows", "installer.iss"),
    ])
    setup = os.path.join(DIST, "ICS-Merger-Windows-Setup.exe")
    print(f"Built {setup}")

    if test:
        install_dir = tempfile.mkdtemp(prefix="ics-merger-install-")
        run([setup, "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/CURRENTUSER",
             "/MERGETASKS=!desktopicon", f"/DIR={install_dir}"])
        try:
            self_test(os.path.join(install_dir, f"{APP_NAME}.exe"))
        finally:
            uninstaller = os.path.join(install_dir, "unins000.exe")
            if os.path.exists(uninstaller):
                run([uninstaller, "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART"])
    return setup


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--test", action="store_true", help="self-test the built installer")
    args = parser.parse_args()

    if sys.platform == "darwin":
        build_macos(args.test)
    elif sys.platform == "win32":
        build_windows(args.test)
    else:
        sys.exit("Installers are built on macOS or Windows only.")


if __name__ == "__main__":
    main()
