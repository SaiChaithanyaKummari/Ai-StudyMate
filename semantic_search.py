
from pathlib import Path
import re
from sentence_transformers import SentenceTransformer, util

# Locate the notes file
NOTES_FILE = Path(__file__).parent / "data" / "study_notes.txt"

# Load a small model for comparing text meanings
print("Loading semantic search model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def search_notes(question):
    notes = NOTES_FILE.read_text(encoding="utf-8")
    sentences = [
        sentence.strip()
        for sentence in re.split(r"[.!?]\s*", notes.strip())
        if sentence.strip()
    ]

    # Convert notes and question into embeddings
    note_embeddings = model.encode(sentences, convert_to_tensor=True)
    question_embedding = model.encode(question, convert_to_tensor=True)

    # Calculate meaning similarity
    scores = util.cos_sim(question_embedding, note_embeddings)[0]

    # Select the two most relevant sentences
    best_indices = scores.argsort(descending=True)[:2]

    return [
        (sentences[index], scores[index].item())
        for index in best_indices
    ]


question = input("Ask StudyMate a question: ")

print("\nBest matching information:")
for answer, score in search_notes(question):
    print(f"- {answer} (similarity: {score:.3f})")
