
from pathlib import Path
import re

from sentence_transformers import SentenceTransformer, util
import ollama

# Find your study notes
NOTES_FILE = Path(__file__).parent / "data" / "study_notes.txt"

print("Loading semantic search model...")
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def chat_with_ollama(prompt):
    """Send one prompt to Ollama and return the model's text."""
    return ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": prompt}],
    )["message"]["content"].strip()


def retrieve_notes(question):
    """Find relevant sentences and their similarity scores."""
    notes = NOTES_FILE.read_text(encoding="utf-8")

    sentences = [
        sentence.strip()
        for sentence in re.split(r"[.!?]\s*", notes.strip())
        if sentence.strip()
    ]

    if not sentences:
        return []

    note_embeddings = embedding_model.encode(
        sentences, convert_to_tensor=True
    )
    question_embedding = embedding_model.encode(
        question, convert_to_tensor=True
    )

    scores = util.cos_sim(question_embedding, note_embeddings)[0]

    threshold = 0.50
    ranked_indices = scores.argsort(descending=True)

    results = []

    for index in ranked_indices:
        score = scores[index].item()

        if score < threshold:
            break

        results.append({
            "text": sentences[index],
            "score": round(score, 3)
        })

        if len(results) == 2:
            break

    return results


def ask_studymate(question):
    """Retrieve notes and generate an answer using Qwen."""
    context = retrieve_notes(question)

    if not context:
        return [], (
            "The study notes do not contain enough information "
            "to answer this question."
        )

    note_texts = [item["text"] for item in context]
    notes_text = "\n".join(note_texts)

    # Stage 1: Check whether the notes can answer the question.
    check_prompt = f"""
Decide whether the study notes contain enough information
to answer the student's question.

Reply with only YES or NO.

STUDY NOTES:
{notes_text}

STUDENT QUESTION:
{question}

Can the question be answered using these notes?
"""

    try:
        decision = chat_with_ollama(check_prompt).upper()
    except Exception as error:
        raise RuntimeError(
            "Could not connect to Ollama. Start Ollama and install "
            f"qwen2.5:3b. Original error: {error}"
        ) from error

    if not decision.startswith("YES"):
        return context, (
            "The study notes do not contain enough information "
            "to answer this question."
        )

    # Stage 2: Generate an answer using the supplied notes.
    prompt = f"""
You are StudyMate, an AI assistant that answers questions
using only the supplied study notes.


STRICT RULES:
1. Use only facts explicitly stated in the study notes.
2. Do not add examples, applications, explanations, or details
   that are not explicitly present in the notes.
3. You may simplify the wording, but preserve the original meaning.
4. If the notes do not directly answer the question, reply exactly:
   "The study notes do not contain enough information to answer this question."
5. Do not use your general knowledge.


STUDY NOTES:
{notes_text}

STUDENT QUESTION:
{question}

ANSWER:
"""

    try:
        answer = chat_with_ollama(prompt)
    except Exception as error:
        raise RuntimeError(
            "Could not connect to Ollama. Start Ollama and install "
            f"qwen2.5:3b. Original error: {error}"
        ) from error

    return context, answer


if __name__ == "__main__":
    print("\nStudyMate is ready! Type 'exit' to stop.")

    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            context, answer = ask_studymate(question)

            print("\nRelevant notes:")
            for note in context:
                print("-", note)

            print("\nStudyMate's answer:")
            print(answer)

        except Exception as error:
            print(f"\nSomething went wrong: {error}")
            print("Check that Ollama is running and the model is installed.")
