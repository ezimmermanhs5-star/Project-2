"""
main.py
Entry point for the Grade Entry Application.
"""

from PyQt6.QtWidgets import QApplication
import sys

from display import GradeWindow
from logic import GradeRepository, GradeService, GradeController


def main() -> None:
    """Start the Grade Entry Application."""
    app = QApplication(sys.argv)

    repository = GradeRepository("grades.csv")
    service = GradeService(repository)
    window = GradeWindow()
    controller = GradeController(window, service)

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()