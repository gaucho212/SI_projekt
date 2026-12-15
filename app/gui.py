from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QButtonGroup,
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QRadioButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from app.engine import ExpertSystemEngine, UIState
from app.resource_loader import ResourceLoader


APP_STYLESHEET = """
QMainWindow {
    background-color: #f5f6f8;
}
QFrame#card {
    background-color: #ffffff;
    border: 1px solid #e1e4e8;
    border-radius: 12px;
}
QLabel#questionTitle, QLabel#resultTitle {
    font-size: 20px;
    font-weight: 700;
    color: #1f2328;
}
QLabel#resultTitle[stateType="stop"] {
    color: #cf222e;
}
QLabel#resultTitle[stateType="retry"] {
    color: #9a6700;
}
QLabel#resultDescription {
    font-size: 14px;
    color: #424a53;
    line-height: 1.45;
}
QRadioButton, QCheckBox {
    font-size: 15px;
    color: #24292f;
    padding: 8px 10px;
    spacing: 10px;
    border-radius: 6px;
}
QRadioButton:hover, QCheckBox:hover {
    background-color: #f0f3f6;
}
QPushButton {
    font-size: 14px;
    font-weight: 600;
    padding: 8px 18px;
    border-radius: 8px;
    border: 1px solid #d0d7de;
    background-color: #ffffff;
    color: #24292f;
}
QPushButton:hover {
    background-color: #f3f4f6;
}
QPushButton:disabled {
    color: #8c959f;
    background-color: #f6f8fa;
}
QPushButton#primaryButton {
    background-color: #0969da;
    border-color: #0969da;
    color: #ffffff;
}
QPushButton#primaryButton:hover {
    background-color: #0860ca;
}
QPushButton#primaryButton:disabled {
    background-color: #94c0f4;
    border-color: #94c0f4;
}
QPushButton[langButton="true"] {
    padding: 4px 10px;
    font-size: 12px;
}
QPushButton[langButton="true"]:checked {
    background-color: #24292f;
    border-color: #24292f;
    color: #ffffff;
}
"""


class MainWindow(QMainWindow):
    """Generyczne okno GUI dla systemu eksperckiego opartego o CLIPS."""

    def __init__(
        self,
        engine: ExpertSystemEngine,
        resources: ResourceLoader,
    ) -> None:
        super().__init__()
        self.engine = engine
        self.resources = resources
        self.current_state: UIState | None = None

        self._option_widgets: list[tuple[str, QRadioButton | QCheckBox]] = []
        self._radio_group: QButtonGroup | None = None
        self._lang_buttons: dict[str, QPushButton] = {}

        self.setMinimumSize(640, 480)
        self.setStyleSheet(APP_STYLESHEET)

        self._build_ui()
        self._start_session()

    # ------------------------------------------------------------------
    # Budowa układu okna
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)

        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(24, 20, 24, 20)
        root_layout.setSpacing(16)

        # Pasek górny: wybór języka (przyciski wygenerowane z plików lang_*.json)
        top_bar = QHBoxLayout()
        top_bar.addStretch()

        self.lang_label = QLabel()
        top_bar.addWidget(self.lang_label)

        for lang_code in self.resources.available_languages():
            btn = QPushButton(lang_code.upper())
            btn.setCheckable(True)
            btn.setProperty("langButton", True)
            btn.setChecked(lang_code == self.resources.current_lang)
            btn.clicked.connect(lambda _checked, code=lang_code: self._on_language_change(code))
            self._lang_buttons[lang_code] = btn
            top_bar.addWidget(btn)

        root_layout.addLayout(top_bar)

        # Karta centralna z przełącznikiem widoków (pytanie / wynik)
        card = QFrame()
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 28, 28, 28)

        self.stack = QStackedWidget()
        self.question_page = self._build_question_page()
        self.result_page = self._build_result_page()
        self.stack.addWidget(self.question_page)
        self.stack.addWidget(self.result_page)

        card_layout.addWidget(self.stack)
        root_layout.addWidget(card, stretch=1)

        # Pasek nawigacji u dołu
        nav_bar = QHBoxLayout()
        self.btn_back = QPushButton()
        self.btn_back.clicked.connect(self._on_back)

        self.btn_restart = QPushButton()
        self.btn_restart.clicked.connect(self._start_session)

        self.btn_primary = QPushButton()
        self.btn_primary.setObjectName("primaryButton")
        self.btn_primary.clicked.connect(self._on_primary_action)

        nav_bar.addWidget(self.btn_back)
        nav_bar.addWidget(self.btn_restart)
        nav_bar.addStretch()
        nav_bar.addWidget(self.btn_primary)

        root_layout.addLayout(nav_bar)

    def _build_question_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(16)

        self.question_label = QLabel()
        self.question_label.setObjectName("questionTitle")
        self.question_label.setWordWrap(True)
        layout.addWidget(self.question_label)

        self.options_container = QWidget()
        self.options_layout = QVBoxLayout(self.options_container)
        self.options_layout.setContentsMargins(0, 8, 0, 8)
        self.options_layout.setSpacing(6)
        layout.addWidget(self.options_container)

        layout.addStretch()
        return page

    def _build_result_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(16)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.result_title = QLabel()
        self.result_title.setObjectName("resultTitle")
        self.result_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_title.setWordWrap(True)
        layout.addWidget(self.result_title)

        self.result_image = QLabel()
        self.result_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.result_image)

        self.result_description = QLabel()
        self.result_description.setObjectName("resultDescription")
        self.result_description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_description.setWordWrap(True)
        layout.addWidget(self.result_description)

        layout.addStretch()
        return page

    # ------------------------------------------------------------------
    # Renderowanie stanów z silnika CLIPS
    # ------------------------------------------------------------------
    def _start_session(self) -> None:
        self.current_state = self.engine.start()
        self._render_current_state()

    def _render_current_state(self) -> None:
        if self.current_state is None:
            return

        self._refresh_static_labels()
        self.btn_back.setEnabled(self.engine.can_go_back())

        if self.current_state.type == "question":
            self._render_question(self.current_state)
        else:
            self._render_result(self.current_state)

    def _refresh_static_labels(self) -> None:
        self.setWindowTitle(self.resources.get_ui_text("window_title"))
        self.lang_label.setText(self.resources.get_ui_text("language_label"))
        self.btn_back.setText(self.resources.get_ui_text("btn_back"))
        self.btn_restart.setText(self.resources.get_ui_text("btn_restart"))

    def _render_question(self, state: UIState) -> None:
        self.stack.setCurrentWidget(self.question_page)
        self.question_label.setText(self.resources.get_question_text(state.id))

        # Czyszczenie poprzednich przycisków odpowiedzi
        self._clear_options()

        is_multiple = state.selection_mode == "multiple"
        if not is_multiple:
            self._radio_group = QButtonGroup(self)
            self._radio_group.setExclusive(True)

        for answer_id in state.answers:
            label = self.resources.get_answer_label(state.id, answer_id)
            widget = QCheckBox(label) if is_multiple else QRadioButton(label)
            widget.toggled.connect(self._update_primary_button_state)

            if self._radio_group is not None and isinstance(widget, QRadioButton):
                self._radio_group.addButton(widget)

            self.options_layout.addWidget(widget)
            self._option_widgets.append((answer_id, widget))

        self.btn_primary.setText(self.resources.get_ui_text("btn_next"))
        self.btn_primary.setVisible(True)
        self._update_primary_button_state()

    def _render_result(self, state: UIState) -> None:
        self.stack.setCurrentWidget(self.result_page)
        result = self.resources.get_result(state.type, state.id)

        self.result_title.setProperty("stateType", state.type)
        self.result_title.style().unpolish(self.result_title)
        self.result_title.style().polish(self.result_title)

        self.result_title.setText(result["title"])
        self.result_description.setText(result["description"])

        image_path = result["image_path"]
        if image_path is not None and image_path.exists():
            pixmap = QPixmap(str(image_path))
            scaled = pixmap.scaled(
                220,
                220,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.result_image.setPixmap(scaled)
            self.result_image.setVisible(True)
        else:
            self.result_image.clear()
            self.result_image.setVisible(False)

        if state.type == "retry":
            self.btn_primary.setText(self.resources.get_ui_text("btn_retry"))
            self.btn_primary.setEnabled(True)
            self.btn_primary.setVisible(True)
        else:
            self.btn_primary.setVisible(False)

    def _clear_options(self) -> None:
        for _ans_id, widget in self._option_widgets:
            self.options_layout.removeWidget(widget)
            widget.deleteLater()
        self._option_widgets.clear()
        self._radio_group = None

    # ------------------------------------------------------------------
    # Obsługa zdarzeń użytkownika
    # ------------------------------------------------------------------
    def _selected_answers(self) -> list[str]:
        return [
            ans_id for ans_id, widget in self._option_widgets
            if widget.isChecked()
        ]

    def _update_primary_button_state(self) -> None:
        if self.current_state and self.current_state.type == "question":
            self.btn_primary.setEnabled(len(self._selected_answers()) > 0)

    def _on_primary_action(self) -> None:
        if self.current_state is None:
            return

        if self.current_state.type == "question":
            selected = self._selected_answers()
            if not selected:
                return
            self.current_state = self.engine.submit_answer(self.current_state.id, selected)
            self._render_current_state()
        elif self.current_state.type == "retry":
            self.current_state = self.engine.go_back(steps=1)
            self._render_current_state()

    def _on_back(self) -> None:
        self.current_state = self.engine.go_back(steps=1)
        self._render_current_state()

    def _on_language_change(self, lang_code: str) -> None:
        self.resources.set_language(lang_code)
        for code, btn in self._lang_buttons.items():
            btn.setChecked(code == lang_code)
        self._render_current_state()
