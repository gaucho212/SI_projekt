from __future__ import annotations

import re
from pathlib import Path

import pytest

from app.engine import ExpertSystemEngine
from app.resource_loader import ResourceLoader

PROJECT_ROOT = Path(__file__).resolve().parent.parent
KB_DIR = PROJECT_ROOT / "kb"
APP_DIR = PROJECT_ROOT / "app"


@pytest.mark.parametrize(
    "answers, expected_type, expected_id",
    [
        # Gałąź: Boss
        (
            [("companion", "boss"), ("boss-ask-to-drinks", "yes"), ("boss-celebrating", "yes")],
            "conclusion",
            "bubbly",
        ),
        (
            [("companion", "boss"), ("boss-ask-to-drinks", "no"), ("boss-asking-raise", "yes")],
            "stop",
            "stop-do-in-office",
        ),
        # Gałąź: Group
        (
            [
                ("companion", "group"),
                ("group-official-function", "yes"),
                ("group-event-type", "going-away-party"),
                ("group-like-person", "yes"),
            ],
            "conclusion",
            "bubbly",
        ),
        # Gałąź: Colleague
        (
            [
                ("companion", "colleague"),
                ("colleague-why", "gripe-about-work"),
                ("colleague-expensed", "no"),
            ],
            "conclusion",
            "beer",
        ),
        # Gałąź: Client (STOP i RETRY)
        (
            [
                ("companion", "client"),
                ("client-close-deal", "no"),
                ("shared-schmoozing", "no"),
                ("shared-have-a-life", "no"),
            ],
            "stop",
            "stop-get-a-life",
        ),
        (
            [
                ("companion", "client"),
                ("client-close-deal", "no"),
                ("shared-schmoozing", "no"),
                ("shared-have-a-life", "yes"),
            ],
            "retry",
            "retry-not-honest",
        ),
    ],
)
def test_representative_paths(
    answers: list[tuple[str, str]],
    expected_type: str,
    expected_id: str,
) -> None:
    engine = ExpertSystemEngine(KB_DIR)
    state = engine.start()

    for q_id, ans in answers:
        assert state.type == "question"
        assert state.id == q_id
        assert ans in state.answers
        state = engine.submit_answer(q_id, ans)

    assert state.type == expected_type
    assert state.id == expected_id


def test_retry_go_back_returns_to_previous_question() -> None:
    engine = ExpertSystemEngine(KB_DIR)
    engine.start()
    engine.submit_answer("companion", "client")
    engine.submit_answer("client-close-deal", "no")
    engine.submit_answer("shared-schmoozing", "no")
    retry_state = engine.submit_answer("shared-have-a-life", "yes")

    assert retry_state.type == "retry"
    restored = engine.go_back(steps=1)
    assert restored.type == "question"
    assert restored.id == "shared-have-a-life"


def test_clips_rules_comply_with_grading_rules() -> None:
    """Audyt plików .clp: brak if/pętli w regułach, brak salience, brak statycznych deffacts."""
    forbidden_patterns = {
        "if w regułach (-50%)": r"\(\s*if\b",
        "pętla while (-50%)": r"\(\s*while\b",
        "pętla loop-for-count (-50%)": r"\(\s*loop-for-count\b",
        "priorytet salience (-20%)": r"\(\s*salience\b",
        "statyczne deffacts (poprawka!)": r"\(\s*deffacts\b",
    }

    for clp_file in KB_DIR.glob("*.clp"):
        # Usuwamy komentarze CLIPS przed sprawdzeniem
        lines = [
            line.split(";", 1)[0]
            for line in clp_file.read_text(encoding="utf-8").splitlines()
        ]
        code = "\n".join(lines)

        for reason, pattern in forbidden_patterns.items():
            assert not re.search(pattern, code, flags=re.IGNORECASE), (
                f"Naruszenie regulaminu ({reason}) w pliku {clp_file.name}"
            )


def test_python_layer_has_no_domain_leakage() -> None:
    """Audyt modularności (-50%): warstwa Pythona nie może zawierać danych przedmiotowych."""
    forbidden_domain_terms = [
        "martini",
        "bubbly",
        "highball",
        "lowball",
        "fancy-cocktail",
        "non-alcoholic",
        "boss-ask-to-drinks",
        "shared-schmoozing",
        "stop-do-in-office",
    ]

    for py_file in APP_DIR.glob("*.py"):
        content = py_file.read_text(encoding="utf-8").lower()
        for term in forbidden_domain_terms:
            assert term not in content, (
                f"Wyciek wiedzy dziedzinowej ('{term}') w warstwie Pythona: {py_file.name}"
            )


def test_all_language_files_match_knowledge_base() -> None:
    """Waliduje każdy plik resources/lang_*.json (EN, PL itd.) względem całego drzewa CLIPS."""
    engine = ExpertSystemEngine(KB_DIR)
    base_loader = ResourceLoader(PROJECT_ROOT, default_lang="en")
    languages = base_loader.available_languages()
    assert languages, "Brak plików językowych w resources/"

    # Zbieramy wszystkie ID pytań, odpowiedzi i wyników z silnika
    questions: dict[str, set[str]] = {}
    terminals: set[tuple[str, str]] = set()

    def collect(path: list[tuple[str, str]]) -> None:
        state = engine.start()
        for q_id, ans in path:
            state = engine.submit_answer(q_id, ans)
        if state.type == "question":
            questions.setdefault(state.id, set()).update(state.answers)
            for ans in state.answers:
                collect(path + [(state.id, ans)])
        else:
            terminals.add((state.type, state.id))

    collect([])

    for lang in languages:
        loader = ResourceLoader(PROJECT_ROOT, default_lang=lang)
        for q_id, ans_ids in questions.items():
            assert not loader.get_question_text(q_id).startswith("[missing"), (
                f"[{lang}] Brak pytania '{q_id}'"
            )
            for ans_id in ans_ids:
                assert ans_id in loader._data["questions"][q_id]["answers"], (
                    f"[{lang}] Brak odpowiedzi '{ans_id}' w pytaniu '{q_id}'"
                )
        for state_type, res_id in terminals:
            res = loader.get_result(state_type, res_id)
            assert res["description"], f"[{lang}] Brak opisu dla {state_type}:{res_id}"
