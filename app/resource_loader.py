from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ResourceLoader:
    """Wczytuje teksty i ścieżki zasobów z zewnętrznych plików resources/lang_*.json."""

    _RESULT_SECTIONS = {
        "conclusion": "conclusions",
        "stop": "stops",
        "retry": "retries",
    }

    def __init__(self, base_dir: Path | str, default_lang: str = "en") -> None:
        self.base_dir = Path(base_dir)
        self.resources_dir = self.base_dir / "resources"
        self.current_lang: str = default_lang
        self._data: dict[str, Any] = {}
        self.set_language(default_lang)

    def available_languages(self) -> list[str]:
        """Zwraca listę kodów dostępnych języków na podstawie plików lang_*.json."""
        return sorted(
            path.stem.removeprefix("lang_")
            for path in self.resources_dir.glob("lang_*.json")
        )

    def set_language(self, lang_code: str) -> None:
        lang_file = self.resources_dir / f"lang_{lang_code}.json"
        if not lang_file.exists():
            raise FileNotFoundError(f"Brak pliku językowego: {lang_file}")

        with lang_file.open("r", encoding="utf-8") as f:
            self._data = json.load(f)
        self.current_lang = lang_code

    def get_ui_text(self, key: str) -> str:
        return self._data.get("ui", {}).get(key, f"[{key}]")

    def get_question_text(self, question_id: str) -> str:
        return (
            self._data.get("questions", {})
            .get(question_id, {})
            .get("text", f"[missing question: {question_id}]")
        )

    def get_answer_label(self, question_id: str, answer_id: str) -> str:
        return (
            self._data.get("questions", {})
            .get(question_id, {})
            .get("answers", {})
            .get(answer_id, answer_id)
        )

    def get_result(self, state_type: str, result_id: str) -> dict[str, Any]:
        """Zwraca słownik z kluczami: title, description, image_path (Path | None)."""
        section = self._RESULT_SECTIONS.get(state_type)
        entry = self._data.get(section, {}).get(result_id, {}) if section else {}

        raw_image = entry.get("image")
        image_path = (self.base_dir / raw_image) if raw_image else None

        return {
            "title": entry.get("title", result_id),
            "description": entry.get("description", ""),
            "image_path": image_path,
        }
