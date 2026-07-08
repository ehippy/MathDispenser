"""Tests for scoreboard module."""

import json
import os
import tempfile
import unittest

from scoreboard import (
    load_score,
    update_score,
    get_new_milestones,
    save_score,
    announce,
)


class TestLoadScore(unittest.TestCase):
    def test_empty_file_returns_defaults(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("")
            f.flush()
            name = f.name
        try:
            result = load_score(name)
            self.assertEqual(result["correct"], 0)
            self.assertEqual(result["streak"], 0)
            self.assertEqual(result["max_streak"], 0)
        finally:
            os.unlink(name)

    def test_corrupt_json_returns_defaults(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("not json!!!")
            f.flush()
            name = f.name
        try:
            result = load_score(name)
            self.assertEqual(result["correct"], 0)
        finally:
            os.unlink(name)

    def test_missing_key_returns_defaults(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump({"correct": 5}, f)
            f.flush()
            name = f.name
        try:
            result = load_score(name)
            self.assertEqual(result["correct"], 5)
            self.assertEqual(result["streak"], 0)
            self.assertEqual(result["max_streak"], 0)
        finally:
            os.unlink(name)

    def test_valid_file_returns_data(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump({"correct": 10, "incorrect": 3, "streak": 2, "max_streak": 5, "milestones": []}, f)
            f.flush()
            name = f.name
        try:
            result = load_score(name)
            self.assertEqual(result["correct"], 10)
            self.assertEqual(result["incorrect"], 3)
            self.assertEqual(result["streak"], 2)
            self.assertEqual(result["max_streak"], 5)
        finally:
            os.unlink(name)

    def test_list_milestones_loaded(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump({"correct": 5, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": [5]}, f)
            f.flush()
            name = f.name
        try:
            result = load_score(name)
            self.assertEqual(result["milestones"], [5])
        finally:
            os.unlink(name)


class TestUpdateScore(unittest.TestCase):
    def test_correct_increments_correct(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = update_score(score, True)
        self.assertEqual(result["correct"], 1)

    def test_incorrect_increments_incorrect(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = update_score(score, False)
        self.assertEqual(result["incorrect"], 1)

    def test_correct_increments_streak(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = update_score(score, True)
        self.assertEqual(result["streak"], 1)
        result = update_score(result, True)
        self.assertEqual(result["streak"], 2)

    def test_incorrect_resets_streak(self):
        score = {"correct": 0, "incorrect": 0, "streak": 3, "max_streak": 0, "milestones": []}
        result = update_score(score, False)
        self.assertEqual(result["streak"], 0)

    def test_correct_updates_max_streak(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = update_score(score, True)
        result = update_score(result, True)
        self.assertEqual(result["max_streak"], 2)

    def test_max_streak_only_increases(self):
        score = {"correct": 0, "incorrect": 0, "streak": 5, "max_streak": 10, "milestones": []}
        result = update_score(score, False)
        result = update_score(result, True)
        self.assertEqual(result["streak"], 1)
        self.assertEqual(result["max_streak"], 10)

    def test_save_to_disk(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("{}")
            f.flush()
            name = f.name
        try:
            score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
            update_score(score, True, name)
            saved = load_score(name)
            self.assertEqual(saved["correct"], 1)
        finally:
            os.unlink(name)

    def test_mutates_in_place(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        update_score(score, True)
        self.assertEqual(score["correct"], 1)


class TestGetNewMilestones(unittest.TestCase):
    def test_achieve_5(self):
        score = {"correct": 4, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        update_score(score, True)
        new = get_new_milestones(score)
        self.assertEqual(new, ["5 correct! Nice start!"])

    def test_no_new_milestone(self):
        score = {"correct": 10, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": [5, 10]}
        update_score(score, True)
        new = get_new_milestones(score)
        self.assertEqual(new, [])

    def test_multiple_milestones(self):
        score = {"correct": 9, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        update_score(score, True)
        new = get_new_milestones(score)
        self.assertIn("10 correct! You're on fire!", new)

    def test_large_number(self):
        score = {"correct": 99, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        update_score(score, True)
        new = get_new_milestones(score)
        self.assertIn("100 correct! You're a genius!", new)


class TestAnnounce(unittest.TestCase):
    def test_new_milestone_announces(self):
        score = {"correct": 5, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = announce(score, ["5 correct! Nice start!"])
        self.assertIsNotNone(result)
        self.assertIn("5 correct", result)
        self.assertIn("Keep it up!", result)

    def test_no_milestone_returns_none(self):
        score = {"correct": 1, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = announce(score, [])
        self.assertIsNone(result)

    def test_decade_celebration(self):
        score = {"correct": 20, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = announce(score, [])
        self.assertIn("20 right", result)

    def test_not_at_decade(self):
        score = {"correct": 11, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = announce(score, [])
        self.assertIsNone(result)

    def test_zero_returns_none(self):
        score = {"correct": 0, "incorrect": 0, "streak": 0, "max_streak": 0, "milestones": []}
        result = announce(score, [])
        self.assertIsNone(result)


class TestSaveScore(unittest.TestCase):
    def test_round_trip(self):
        score = {"correct": 42, "incorrect": 7, "streak": 3, "max_streak": 5, "milestones": [5]}
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            f.write("{}")
            f.flush()
            name = f.name
        try:
            save_score(score, name)
            loaded = load_score(name)
            self.assertEqual(loaded, score)
        finally:
            os.unlink(name)


if __name__ == "__main__":
    unittest.main()
