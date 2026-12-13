from pathlib import Path

from app.engine import ExpertSystemEngine
from app.resource_loader import ResourceLoader

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_all_decision_paths_and_json_consistency() -> None:
    engine = ExpertSystemEngine(PROJECT_ROOT / "kb")
    loader = ResourceLoader(PROJECT_ROOT, default_lang="en")

    reached_terminals: list[tuple[str, str]] = []

    def walk(path: list[tuple[str, str]]) -> None:
        state = engine.start()
        for q_id, ans in path:
            state = engine.submit_answer(q_id, ans)

        if state.type == "question":
            assert state.answers, f"Pytanie {state.id} nie ma odpowiedzi!"
            q_text = loader.get_question_text(state.id)
            assert not q_text.startswith("[missing"), f"Brak pytania w JSON: {state.id}"

            for ans in state.answers:
                # Sprawdzamy, czy etykieta odpowiedzi istnieje w JSON
                assert ans in loader._data["questions"][state.id]["answers"], (
                    f"Brak odpowiedzi '{ans}' dla pytania '{state.id}' w JSON"
                )
                walk(path + [(state.id, ans)])
        else:
            assert state.type in {"conclusion", "stop", "retry"}
            result = loader.get_result(state.type, state.id)
            assert result["description"], f"Brak opisu dla {state.type}:{state.id}"
            reached_terminals.append((state.type, state.id))

    walk([])
    # Diagram ma kilkadziesiąt ścieżek końcowych
    assert len(reached_terminals) >= 30


def test_go_back_restores_previous_question() -> None:
    engine = ExpertSystemEngine(PROJECT_ROOT / "kb")

    s0 = engine.start()
    assert s0.type == "question"
    assert not engine.can_go_back()

    s1 = engine.submit_answer(s0.id, s0.answers[0])
    assert engine.can_go_back()
    assert s1.id != s0.id

    s_back = engine.go_back()
    assert s_back == s0
    assert not engine.can_go_back()
