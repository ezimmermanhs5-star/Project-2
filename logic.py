"""
logic.py
Model + Controller logic for the Grade Entry Application.
"""

from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import List
import csv

from display import GradeWindow

# Exceptions

class InvalidNameError(Exception):
    pass


class InvalidScoreError(Exception):
    pass


# Data Model

@dataclass
class GradeRecord:
    name: str
    scores: List[int]
    final: float


# Repository

class GradeRepository:
    """Handles reading/writing grades to CSV."""

    def __init__(self, file_path: str) -> None:
        self._file_path = Path(file_path)
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        if not self._file_path.exists():
            with self._file_path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["name", "score1", "score2", "score3", "score4", "final"])

    def save_record(self, record: GradeRecord) -> None:
        row = [record.name] + record.scores + [record.final]
        while len(row) < 6:
            row.insert(-1, 0)

        with self._file_path.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row)


# Grade Logic

class GradeService:
    """Validates input, computes grades, and stores records."""

    def __init__(self, repository: GradeRepository) -> None:
        self._repo = repository

    def validate_name(self, name: str) -> None:
        name = name.strip()

        if not name:
            raise InvalidNameError("Name cannot be empty.")

        # Allow multi-word names but letters only
        if not all(part.isalpha() for part in name.split()):
            raise InvalidNameError("Name must contain letters only.")

    def validate_scores(self, scores: List[str]) -> List[int]:
        validated = []
        for s in scores:
            if not s.isdigit():
                raise InvalidScoreError("Scores must be integers.")
            value = int(s)
            if not (0 <= value <= 100):
                raise InvalidScoreError("Scores must be between 0 and 100.")
            validated.append(value)
        return validated

    def compute_final(self, scores: List[int]) -> float:
        return max(scores)

    def create_record(self, name: str, scores: List[str]) -> GradeRecord:
        self.validate_name(name)
        validated_scores = self.validate_scores(scores)
        final = self.compute_final(validated_scores)
        return GradeRecord(name, validated_scores, final)

    def save(self, record: GradeRecord) -> None:
        self._repo.save_record(record)


# Controller

class GradeController:
    """Connects GUI with business logic."""

    def __init__(self, view: GradeWindow, service: GradeService) -> None:
        self._view = view
        self._service = service
        self._connect()

    def _connect(self) -> None:
        self._view.submit_button.clicked.connect(self.on_submit)

    def on_submit(self) -> None:
        name = self._view.get_student_name()
        scores = self._view.get_scores()

        try:
            record = self._service.create_record(name, scores)
            self._service.save(record)

        except (InvalidNameError, InvalidScoreError) as exc:
            self._view.show_error_box(str(exc))
            self._view.set_message(str(exc), "red")
            return

        except Exception as exc:
            self._view.show_error_box(f"Unexpected error: {exc}")
            self._view.set_message(f"Unexpected error: {exc}", "red")
            return

        self._view.set_message(f"Submitted. Final grade: {record.final}", "green")
        self._view.clear_inputs()