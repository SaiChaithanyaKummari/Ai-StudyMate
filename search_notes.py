
from pathlib import Path
import re

NOTES_FILE = Path(__file__).parent / "data" / "study_notes.txt"

STOP_WORDS = {
    "what", "is", "are", "the", "a", "an",
    "of", "in", "to", "for", "and", "how",
    "does", "do", "i", "you", "it", "with"
}


def get_words(text):
    words = re.findall(r"\b[a-z]+\b", text.lower())
    return set(words) - STOP_WORDS


def search_notes(question):
    notes = NOTES_FILE.read_text(encoding="utf-8")
    sentences = re.split(r"[.!?]\s*", notes.strip())

    question_words = get_words(question)
    results = []

    for sentence in sentences:
        if not sentence.strip():
            continue

        sentence_words = get_words(sentence)
        score = len(question_words & sentence_words)

        if score > 0:
            results.append((score, sentence.strip()))

    results.sort(key=lambda item: item[0], reverse=True)

    return [sentence for score, sentence in results[:2]]


question = input("Ask StudyMate a question: ")
answers = search_notes(question)

if answers:
    print("\nBest matching information:")
    for answer in answers:
        print("-", answer)
else:
    print("I could not find matching information in your notes.")
