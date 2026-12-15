from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
DIST_DIR = PROJECT_ROOT / "dist"
RELEASE_DIR = DIST_DIR / "AfterWorkDrinkAdvisor"
APP_NAME = "AfterWorkDrinkAdvisor"


def build() -> None:
    if RELEASE_DIR.exists():
        shutil.rmtree(RELEASE_DIR)

    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--windowed",
        "--name",
        APP_NAME,
        "--collect-all",
        "clips",
        "--hidden-import",
        "_cffi_backend",
        str(PROJECT_ROOT / "main.py"),
    ]

    print("Uruchamianie PyInstaller...")
    subprocess.run(cmd, check=True, cwd=PROJECT_ROOT)

    RELEASE_DIR.mkdir(parents=True, exist_ok=True)

    exe_suffix = ".exe" if sys.platform == "win32" else ""
    built_exe = DIST_DIR / f"{APP_NAME}{exe_suffix}"
    shutil.move(str(built_exe), str(RELEASE_DIR / built_exe.name))

    # Kopiujemy zewnętrzne zasoby i bazę wiedzy OBOK pliku wykonywalnego
    shutil.copytree(PROJECT_ROOT / "kb", RELEASE_DIR / "kb")
    shutil.copytree(PROJECT_ROOT / "resources", RELEASE_DIR / "resources")

    print(f"\nGotowa paczka znajduje się w: {RELEASE_DIR}")
    print("Zawartość paczki:")
    for item in sorted(RELEASE_DIR.iterdir()):
        print(f"  - {item.name}")


if __name__ == "__main__":
    build()
