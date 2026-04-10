import json
from openai import OpenAI
import config

_client = OpenAI(base_url=config.LLM_BASE_URL, api_key="none")


def generate_question(difficulty: str) -> str:
    response = _client.chat.completions.create(
        model=config.LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    f"You are a friendly quiz machine for kids. "
                    f"Generate exactly one short question appropriate for a {difficulty} student. "
                    f"Vary the subject: math, general knowledge, science, reasoning — mix it up. "
                    f"Output only the question itself, no preamble, no numbering."
                ),
            },
            {"role": "user", "content": "Give me a question."},
        ],
        temperature=0.9,
    )
    return response.choices[0].message.content.strip()


def grade_answer(question: str, answer: str) -> bool:
    response = _client.chat.completions.create(
        model=config.LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a patient, encouraging quiz judge for kids. "
                    "Given a question and a child's spoken answer, decide if the answer is correct or close enough. "
                    "Be generous — partial understanding counts. "
                    'Respond with JSON only, exactly like: {"correct": true, "feedback": "Great job!"} '
                    "No other text."
                ),
            },
            {
                "role": "user",
                "content": f"Question: {question}\nAnswer: {answer}",
            },
        ],
        temperature=0.2,
    )
    raw = response.choices[0].message.content.strip()
    try:
        result = json.loads(raw)
        return bool(result.get("correct", False))
    except (json.JSONDecodeError, AttributeError):
        return False
