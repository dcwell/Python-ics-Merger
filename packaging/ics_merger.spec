# PyInstaller spec for the ICS Merger desktop app. Build with packaging/build.py.
# -*- mode: python ; coding: utf-8 -*-

import os
import re
import sys

ROOT = os.path.dirname(SPECPATH)  # noqa: F821 (SPECPATH is provided by PyInstaller)
ICONS = os.path.join(SPECPATH, "icons")  # noqa: F821
APP_NAME = "ICS Merger"

with open(os.path.join(ROOT, "src", "ics_merger", "__init__.py")) as f:
    VERSION = re.search(r'__version__\s*=\s*"([^"]+)"', f.read()).group(1)

a = Analysis(  # noqa: F821
    [os.path.join(SPECPATH, "app_entry.py")],  # noqa: F821
    pathex=[os.path.join(ROOT, "src")],
    hiddenimports=["ics_merger.cli", "ics_merger.gui", "ics_merger.merger"],
    excludes=["pytest", "PIL"],
    noarchive=False,
)
pyz = PYZ(a.pure)  # noqa: F821

exe = EXE(  # noqa: F821
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=APP_NAME,
    console=False,
    icon=os.path.join(ICONS, "icon.icns" if sys.platform == "darwin" else "icon.ico"),
    upx=False,
)

coll = COLLECT(exe, a.binaries, a.datas, name=APP_NAME, upx=False)  # noqa: F821

if sys.platform == "darwin":
    app = BUNDLE(  # noqa: F821
        coll,
        name=f"{APP_NAME}.app",
        icon=os.path.join(ICONS, "icon.icns"),
        bundle_identifier="com.dcwell.icsmerger",
        version=VERSION,
        info_plist={
            "CFBundleDisplayName": APP_NAME,
            "CFBundleShortVersionString": VERSION,
            "CFBundleVersion": VERSION,
            "NSHighResolutionCapable": True,
            "NSHumanReadableCopyright": "MIT License - Denali Cornwell",
            "LSApplicationCategoryType": "public.app-category.productivity",
        },
    )
