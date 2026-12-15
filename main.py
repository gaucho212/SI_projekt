from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from app.engine import ExpertSystemEngine
from app.gui import MainWindow
from app.resource_loader import ResourceLoader


def resolve_base_dir() -> Path:
    """Zwraca katalog główny projektu (działa dla Pythona i dla PyInstallera)."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def main() -> None:
    base_dir = resolve_base_dir()

    engine = ExpertSystemEngine(base_dir / "kb")
    resources = ResourceLoader(base_dir, default_lang="en")

    app = QApplication(sys.argv)
    window = MainWindow(engine, resources)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
