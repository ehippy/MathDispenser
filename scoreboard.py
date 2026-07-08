"""Scoreboard: persistent score tracking with milestones and streak detection."""

import json
import os

_DEFAULT_PATH = "scoreboard.json"

_MILESTONES = [
    (5, "5 correct! Nice start!"),
    (10, "10 correct! You're on fire!"),
    (25, "25 correct! Superstar!"),
    (50, "50 correct! Legend status!"),
    (100, "100 correct! You're a genius!"),
]

_DEFAULT_SCORE = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}


def load_score(path: str | None = None) -> dict:
    """Load the score from disk, returning defaults if missing or corrupt."""
    path = path or _DEFAULT_PATH
    try:
        with open(path) as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return dict(_DEFAULT_SCORE)
        # Fill in any missing keys from defaults
        merged = dict(_DEFAULT_SCORE)
        merged.update(data)
        return merged
    except (FileNotFoundError, json.JSONDecodeError):
        return dict(_DEFAULT_SCORE)


def update_score(score: dict, correct: bool, path: str | None = None) -> dict:
    """Update the score with the latest answer and return the new state."""
    score["correct"] = score.get("correct", 0) + (1 if correct else 0)
    score["incorrect"] = score.get("incorrect", 0) + (0 if correct else 1)

    if correct:
        score["streak"] = score.get("streak", 0) + 1
        score["max_streak"] = max(score.get("max_streak", 0), score["streak"])
    else:
        score["streak"] = 0

    if path:
        save_score(score, path)
    return score


def get_new_milestones(score: dict) -> list[str]:
    """Return any milestone messages that were just achieved."""
    correct = score.get("correct", 0)
    milestones = score.get("milestones", [])
    new = []
    for threshold, message in _MILESTONES:
        if correct >= threshold and threshold not in milestones:
            new.append(message)
    return new


def save_score(score: dict, path: str | None = None) -> None:
    """Persist the score to disk."""
    path = path or _DEFAULT_PATH
    with open(path, "w") as f:
        json.dump(score, f)


def announce(score: dict, new_milestones: list[str]) -> str | None:
    """Return a string to speak, or None if nothing to say."""
    if new_milestones:
        return "\n".join(new_milestones) + " Keep it up!"
    correct = score.get("correct", 0)
    if correct > 0 and correct % 10 == 0:
        return f"You've got {correct} right. Nice work!"
    return None
