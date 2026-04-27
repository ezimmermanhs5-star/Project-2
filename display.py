"""
display.py
Loads the UI from proj_2_UI.ui and dynamically creates score fields.
"""

from __future__ import annotations
from typing import List

from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QLabel, QLineEdit
from PyQt6 import uic


class GradeWindow(QMainWindow):
    """Main GUI window for the Grade Entry Application."""

    def __init__(self):
        """Initialize the window and load the .ui file."""
        super().__init__()
        uic.loadUi("proj_2_UI.ui", self)

        self.score_inputs: List[QLineEdit] = []

        # Connect attempts spinbox to dynamic field creation
        self.attempts_input.valueChanged.connect(self.update_score_fields)

        # Initialize score fields
        self.update_score_fields()

    def update_score_fields(self) -> None:
        """Dynamically create score input boxes based on attempts."""
        # Clear existing widgets
        while self.scores_container.count():
            item = self.scores_container.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.score_inputs.clear()

        attempts = self.attempts_input.value()

        for i in range(attempts):
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)

            label = QLabel(f"Score {i+1}:")
            score_input = QLineEdit()
            score_input.setPlaceholderText("0 - 100")

            row_layout.addWidget(label)
            row_layout.addWidget(score_input)

            self.scores_container.addWidget(row_widget)
            self.score_inputs.append(score_input)

    def get_student_name(self) -> str:
        """Return the student's name."""
        return self.name_input.text().strip()

    def get_attempts(self) -> int:
        """Return the number of attempts."""
        return self.attempts_input.value()

    def get_scores(self) -> List[str]:
        """Return all entered scores as strings."""
        return [box.text().strip() for box in self.score_inputs]

    def clear_inputs(self) -> None:
        """Reset all input fields."""
        self.name_input.clear()
        self.attempts_input.setValue(1)
        self.update_score_fields()
        self.message_label.setText("")

    def set_message(self, text: str, color: str) -> None:
        """Display a message in a specific color."""
        self.message_label.setText(text)
        self.message_label.setStyleSheet(f"color: {color};")

    def show_error_box(self, message: str) -> None:
        """Display an error popup."""
        from PyQt6.QtWidgets import QMessageBox
        box = QMessageBox(self)
        box.setWindowTitle("Error")
        box.setText(message)
        box.setIcon(QMessageBox.Icon.Critical)
        box.exec()