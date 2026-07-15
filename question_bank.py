import random

"""Local question bank for MathDispenser.

Provides instant, deterministic questions without requiring LLM network calls.
49 questions across 4 categories: math (26), science (10), general (8), reasoning (5).
"""


# ---------------------------------------------------------------------------
# Question data model
# ---------------------------------------------------------------------------

class Question:
    """A single question with text, answer, category, and difficulty."""

    __slots__ = ("text", "answer", "category", "difficulty")

    def __init__(self, text: str, answer: str, category: str, difficulty: str):
        self.text = text
        self.answer = answer
        self.category = category
        self.difficulty = difficulty

    def __repr__(self) -> str:
        return f"Question({self.text!r}, answer={self.answer!r}, {self.category}, {self.difficulty})"


# ---------------------------------------------------------------------------
# Question collections
# ---------------------------------------------------------------------------

ELEMENTARY_MATH: list[Question] = [
    # Addition
    Question("What is 3 plus 5?", "8", "math", "elementary"),
    Question("What is 7 plus 4?", "11", "math", "elementary"),
    Question("What is 12 plus 6?", "18", "math", "elementary"),
    Question("What is 9 plus 8?", "17", "math", "elementary"),
    Question("What is 15 plus 7?", "22", "math", "elementary"),
    Question("What is 20 plus 5?", "25", "math", "elementary"),
    Question("What is 11 plus 11?", "22", "math", "elementary"),
    Question("What is 25 plus 10?", "35", "math", "elementary"),
    # Subtraction
    Question("What is 10 minus 3?", "7", "math", "elementary"),
    Question("What is 9 minus 4?", "5", "math", "elementary"),
    Question("What is 15 minus 7?", "8", "math", "elementary"),
    Question("What is 20 minus 8?", "12", "math", "elementary"),
    Question("What is 18 minus 9?", "9", "math", "elementary"),
    Question("What is 12 minus 5?", "7", "math", "elementary"),
    # Multiplication
    Question("What is 3 times 4?", "12", "math", "elementary"),
    Question("What is 5 times 6?", "30", "math", "elementary"),
    Question("What is 2 times 8?", "16", "math", "elementary"),
    Question("What is 7 times 3?", "21", "math", "elementary"),
    Question("What is 4 times 5?", "20", "math", "elementary"),
    Question("What is 9 times 2?", "18", "math", "elementary"),
    # Division
    Question("What is 10 divided by 2?", "5", "math", "elementary"),
    Question("What is 20 divided by 4?", "5", "math", "elementary"),
    Question("What is 12 divided by 3?", "4", "math", "elementary"),
    Question("What is 15 divided by 5?", "3", "math", "elementary"),
    Question("What is 8 divided by 2?", "4", "math", "elementary"),
    Question("What is 18 divided by 6?", "3", "math", "elementary"),
]

SCIENCE_KNOWLEDGE: list[Question] = [
    Question("How many legs does a spider have?", "8", "science", "elementary"),
    Question("What planet is known as the Red Planet?", "Mars", "science", "elementary"),
    Question("What do bees make?", "honey", "science", "elementary"),
    Question("What gas do plants need to breathe?", "carbon dioxide", "science", "elementary"),
    Question("What is the center of our solar system?", "the sun", "science", "elementary"),
    Question("How many continents are there?", "7", "science", "elementary"),
    Question("What is the largest ocean on Earth?", "Pacific", "science", "elementary"),
    Question("What animal is known as the King of the Jungle?", "lion", "science", "elementary"),
    Question("What is the hardest natural substance on Earth?", "diamond", "science", "elementary"),
    Question("What part of the plant grows underground?", "root", "science", "elementary"),
]

GENERAL_KNOWLEDGE: list[Question] = [
    Question("How many days are in a week?", "7", "general", "elementary"),
    Question("How many months are in a year?", "12", "general", "elementary"),
    Question("What color do you get when you mix red and yellow?", "orange", "general", "elementary"),
    Question("How many sides does a triangle have?", "3", "general", "elementary"),
    Question("What shape has four equal sides?", "square", "general", "elementary"),
    Question("What shape has three sides?", "triangle", "general", "elementary"),
    Question("How many hours are in a day?", "24", "general", "elementary"),
    Question("How many minutes are in an hour?", "60", "general", "elementary"),
]

REASONING: list[Question] = [
    Question("I have 5 apples. I eat 2. How many do I have left?", "3", "reasoning", "elementary"),
    Question("If a banana costs 3 cents and you have 10 cents, how many can you buy?", "3", "reasoning", "elementary"),
    Question("You have 2 coins that add up to 30 cents. One is not a nickel. What are they?", "a quarter and a nickel", "reasoning", "elementary"),
    Question("What comes next in this pattern: 2, 4, 6, 8, ...?", "10", "reasoning", "elementary"),
    Question("If you have 3 bags with 4 candies each, how many candies total?", "12", "reasoning", "elementary"),
]

ALL_QUESTIONS: list[Question] = (
    ELEMENTARY_MATH
    + SCIENCE_KNOWLEDGE
    + GENERAL_KNOWLEDGE
    + REASONING
)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def pick_question(
    difficulty: str | None = None,
    category: str | None = None,
    *,
    exclude: set[int] | None = None,
) -> Question:
    """Pick a random question from the local bank.

    Args:
        difficulty: Filter by difficulty string (e.g. ``"elementary"``). Pass None
            for no filter.
        category: Filter by category string (e.g. ``"math"``, ``"science"``,
            ``"general"``, ``"reasoning"``). Pass None for no filter.
        exclude: Set of question indices to skip (useful to avoid repeats).

    Returns:
        A ``Question`` instance.

    Raises:
        ValueError: If no questions match the filters.
    """
    pool = list(range(len(ALL_QUESTIONS)))

    if difficulty:
        pool = [i for i in pool if ALL_QUESTIONS[i].difficulty == difficulty]
    if category:
        pool = [i for i in pool if ALL_QUESTIONS[i].category == category]

    if exclude:
        pool = [i for i in pool if i not in exclude]

    if not pool:
        raise ValueError(
            f"No questions found for difficulty={difficulty!r}, "
            f"category={category!r}, exclude={exclude}"
        )

    idx = random.choice(pool)
    return ALL_QUESTIONS[idx]


def get_categories() -> list[str]:
    """Return a sorted list of available categories."""
    return sorted({q.category for q in ALL_QUESTIONS})


def get_difficulties() -> list[str]:
    """Return a sorted list of available difficulties."""
    return sorted({q.difficulty for q in ALL_QUESTIONS})


def get_count(category: str | None = None, difficulty: str | None = None) -> int:
    """Count questions matching optional filters."""
    count = len(ALL_QUESTIONS)
    if category:
        count = sum(1 for q in ALL_QUESTIONS if q.category == category)
    if difficulty:
        count = sum(
            1 for q in ALL_QUESTIONS
            if (category is None or q.category == category)
            and q.difficulty == difficulty
        )
    return count


def get_all_questions() -> list[Question]:
    """Return a copy of all questions (for testing or export)."""
    return list(ALL_QUESTIONS)
