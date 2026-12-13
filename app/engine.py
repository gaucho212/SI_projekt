from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import clips


@dataclass(frozen=True)
class UIState:
    """Reprezentacja faktu (ui-state ...) odczytanego z pamięci roboczej CLIPS."""
    type: str                  # "question" | "conclusion" | "stop" | "retry"
    id: str                    # symbol pytania lub konkluzji (klucz w JSON)
    answers: tuple[str, ...]   # możliwe symbole odpowiedzi (dla type == "question")
    selection_mode: str = "single"  # "single" | "multiple"


class ExpertSystemEngine:
    """Generyczny most między GUI a silnikiem wnioskowania CLIPS (clipspy)."""

    def __init__(self, kb_dir: Path | str) -> None:
        self.kb_dir = Path(kb_dir)
        self.env = clips.Environment()
        self.history: list[tuple[str, tuple[str, ...]]] = []
        self._load_knowledge_base()

    def _load_knowledge_base(self) -> None:
        templates_file = self.kb_dir / "templates.clp"
        if not templates_file.exists():
            raise FileNotFoundError(f"Brak pliku szablonów: {templates_file}")

        # Szablony muszą zostać załadowane przed plikami z regułami
        self.env.load(str(templates_file))

        for clp_file in sorted(self.kb_dir.glob("*.clp")):
            if clp_file.name == "templates.clp":
                continue
            self.env.load(str(clp_file))

    def start(self) -> UIState:
        """Resetuje pamięć roboczą i uruchamia wnioskowanie od początku."""
        self.history.clear()
        self.env.reset()
        self.env.run()
        return self._get_current_ui_state()

    def submit_answer(self, question_id: str, values: str | Iterable[str]) -> UIState:
        """Zapisuje odpowiedź użytkownika jako fakt (answer ...) i wyznacza kolejny stan."""
        if isinstance(values, str):
            normalized = (values,)
        else:
            normalized = tuple(values)

        if not normalized:
            raise ValueError("Należy wybrać co najmniej jedną odpowiedź.")

        self.history.append((question_id, normalized))
        self._retract_ui_states()
        self._assert_answer_facts(question_id, normalized)
        self.env.run()
        return self._get_current_ui_state()

    def go_back(self, steps: int = 1) -> UIState:
        """Cofa dialog o podaną liczbę kroków poprzez odtworzenie faktów z historii."""
        if steps < 1:
            return self._get_current_ui_state()

        for _ in range(min(steps, len(self.history))):
            self.history.pop()

        self.env.reset()
        for q_id, vals in self.history:
            self._assert_answer_facts(q_id, vals)

        self.env.run()
        return self._get_current_ui_state()

    def can_go_back(self) -> bool:
        return len(self.history) > 0

    def _assert_answer_facts(self, question_id: str, values: tuple[str, ...]) -> None:
        template = self.env.find_template("answer")
        for val in values:
            template.assert_fact(
                question=clips.Symbol(question_id),
                value=clips.Symbol(val),
            )

    def _retract_ui_states(self) -> None:
        to_retract = [
            fact for fact in self.env.facts()
            if fact.template.name == "ui-state"
        ]
        for fact in to_retract:
            fact.retract()

    def _get_current_ui_state(self) -> UIState:
        states = [
            fact for fact in self.env.facts()
            if fact.template.name == "ui-state"
        ]
        if len(states) != 1:
            found = [(str(f["type"]), str(f["id"])) for f in states]
            raise RuntimeError(
                f"Oczekiwano dokładnie 1 faktu ui-state, znaleziono {len(states)}: {found}"
            )

        fact = states[0]
        return UIState(
            type=str(fact["type"]),
            id=str(fact["id"]),
            answers=tuple(str(ans) for ans in fact["answers"]),
            selection_mode=str(fact["selection-mode"]),
        )
