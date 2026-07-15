"""Tests for question_bank module."""
import pytest
from question_bank import (
    Question,
    pick_question,
    get_categories,
    get_difficulties,
    get_count,
    get_all_questions,
    ELEMENTARY_MATH,
    SCIENCE_KNOWLEDGE,
    GENERAL_KNOWLEDGE,
    REASONING,
    ALL_QUESTIONS,
)


# ---------------------------------------------------------------------------
# Data integrity
# ---------------------------------------------------------------------------


class TestDataIntegrity:
    def test_all_sublists_aggregate_to_all(self):
        """All categorized lists concatenated equals ALL_QUESTIONS."""
        assert (
            ELEMENTARY_MATH
            + SCIENCE_KNOWLEDGE
            + GENERAL_KNOWLEDGE
            + REASONING
        ) is not ALL_QUESTIONS  # ALL_QUESTIONS is a new list, same content
        assert [q.text for q in (
            ELEMENTARY_MATH
            + SCIENCE_KNOWLEDGE
            + GENERAL_KNOWLEDGE
            + REASONING
        )] == [q.text for q in ALL_QUESTIONS]

    def test_no_duplicate_questions(self):
        """Each question text should be unique."""
        texts = [q.text for q in ALL_QUESTIONS]
        assert len(texts) == len(set(texts))

    def test_all_questions_have_nonempty_fields(self):
        """Every field should be a non-empty string."""
        for q in ALL_QUESTIONS:
            assert q.text.strip(), f"Empty text for {q}"
            assert q.answer.strip(), f"Empty answer for {q.text}"
            assert q.category.strip(), f"Empty category for {q.text}"
            assert q.difficulty.strip(), f"Empty difficulty for {q.text}"

    def test_question_repr(self):
        """Question.__repr__ should include the text."""
        q = Question("What is 2+2?", "4", "math", "elementary")
        assert "What is 2+2?" in repr(q)

    def test_all_questions_are_question_instances(self):
        """ALL_QUESTIONS should contain only Question objects."""
        for q in ALL_QUESTIONS:
            assert isinstance(q, Question)


# ---------------------------------------------------------------------------
# pick_question
# ---------------------------------------------------------------------------


class TestPickQuestion:
    def test_returns_valid_question(self):
        """pick_question should return a valid Question."""
        q = pick_question()
        assert isinstance(q, Question)
        assert q in ALL_QUESTIONS

    def test_difficulty_filter_math(self):
        """Filtering by math category should only return math questions."""
        for _ in range(100):
            q = pick_question(category="math")
            assert q.category == "math"

    def test_difficulty_filter_science(self):
        """Filtering by science category should only return science questions."""
        for _ in range(100):
            q = pick_question(category="science")
            assert q.category == "science"

    def test_difficulty_filter_general(self):
        """Filtering by general category should only return general questions."""
        for _ in range(100):
            q = pick_question(category="general")
            assert q.category == "general"

    def test_difficulty_filter_reasoning(self):
        """Filtering by reasoning category should only return reasoning questions."""
        for _ in range(100):
            q = pick_question(category="reasoning")
            assert q.category == "reasoning"

    def test_difficulty_filter(self):
        """Filtering by difficulty should only return matching questions."""
        for _ in range(100):
            q = pick_question(difficulty="elementary")
            assert q.difficulty == "elementary"

    def test_combined_filters(self):
        """Combined category + difficulty filters should narrow pool."""
        for _ in range(100):
            q = pick_question(category="math", difficulty="elementary")
            assert q.category == "math"
            assert q.difficulty == "elementary"

    def test_exclude(self):
        """exclude should skip specified indices."""
        for _ in range(100):
            q = pick_question(exclude={0, 1})
            assert q is not ALL_QUESTIONS[0]
            assert q is not ALL_QUESTIONS[1]

    def test_exclude_all_raises(self):
        """Excluding every question should raise ValueError."""
        with pytest.raises(ValueError, match="No questions found"):
            pick_question(exclude=set(range(len(ALL_QUESTIONS))))

    def test_bad_category_raises(self):
        """Filtering by non-existent category should raise ValueError."""
        with pytest.raises(ValueError, match="No questions found"):
            pick_question(category="nonexistent")

    def test_bad_difficulty_raises(self):
        """Filtering by non-existent difficulty should raise ValueError."""
        with pytest.raises(ValueError, match="No questions found"):
            pick_question(difficulty="phd")

    def test_randomness(self):
        """pick_question should return varied results across many calls."""
        results = [pick_question() for _ in range(200)]
        # With ~52 questions and 200 calls, should see at least 20 distinct
        distinct = set(r.text for r in results)
        assert len(distinct) >= 20

    def test_math_questions_returned(self):
        """Math category questions should exist."""
        for _ in range(100):
            q = pick_question(category="math")
            assert q.category == "math"

    def test_all_categories_accessible(self):
        """Every listed category should be queryable."""
        for cat in get_categories():
            q = pick_question(category=cat)
            assert q.category == cat


# ---------------------------------------------------------------------------
# get_categories / get_difficulties / get_count
# ---------------------------------------------------------------------------


class TestMetaFunctions:
    def test_get_categories_returns_sorted(self):
        cats = get_categories()
        assert cats == sorted(cats)
        assert set(cats) == {"general", "math", "reasoning", "science"}

    def test_get_difficulties_returns_sorted(self):
        diffs = get_difficulties()
        assert diffs == sorted(diffs)
        assert "elementary" in diffs

    def test_get_count_total(self):
        """get_count() should return total number of questions."""
        assert get_count() == len(ALL_QUESTIONS)

    def test_get_count_by_category(self):
        """get_count(category=...) should return category-specific count."""
        assert get_count(category="math") == len(ELEMENTARY_MATH)
        assert get_count(category="science") == len(SCIENCE_KNOWLEDGE)
        assert get_count(category="general") == len(GENERAL_KNOWLEDGE)
        assert get_count(category="reasoning") == len(REASONING)

    def test_get_count_by_difficulty(self):
        """get_count(difficulty=...) should return difficulty-specific count."""
        all_elem = get_count(difficulty="elementary")
        assert all_elem == len(ALL_QUESTIONS)  # All are elementary

    def test_get_all_questions_returns_copy(self):
        """get_all_questions should return a new list, not the internal one."""
        copy1 = get_all_questions()
        copy2 = get_all_questions()
        assert copy1 is not copy2
        assert copy1 is not ALL_QUESTIONS
