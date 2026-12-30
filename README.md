# AI StudyMate

AI StudyMate is a beginner-friendly Python project that answers questions using
the sentences in `data/study_notes.txt`. It uses semantic search to find relevant
notes and Ollama to create a final answer.

## Features

- Finds relevant notes with sentence embeddings.
- Sends only retrieved notes to Qwen through Ollama.
- Refuses to answer facts that are not in the study notes.
- Provides both a command-line interface and a Gradio web interface.
- Includes a basic test suite.

## Project Files

| File | Purpose |
|---|---|
| `app.py` | Starts the Gradio chat interface. |
| `main.py` | Small beginner example that asks for the user's name. |
| `studymate.py` | Main retrieval and answer-generation logic. |
| `search_notes.py` | Keyword-based note-search example. |
| `semantic_search.py` | Semantic-search-only command-line example. |
| `evaluate.py` | Runs a set of example questions as simple checks. |
| `test_hf_model.py` | Optional Hugging Face model connection test. |
| `data/study_notes.txt` | The study information used as the knowledge base. |
| `requirements.txt` | Python packages required by the project. |
| `tests/test_studymate.py` | Automated tests for retrieval and answers. |
| `CODE_GUIDE.md` | Detailed, line-by-line explanation of every Python file. |

## Step-by-Step Setup

### 1. Open the project in VS Code

Open the `ai-studymate` folder so VS Code can see the project files.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### 3. Install Python packages

```powershell
python -m pip install -r requirements.txt
```

The first semantic-search run may download the sentence-transformer model.

### 4. Install Ollama

Install Ollama, start it, and download the Qwen model:

```powershell
ollama pull qwen2.5:3b
```

Keep Ollama running while using `app.py`, `studymate.py`, or `evaluate.py`.

### 5. Start the web app

```powershell
python app.py
```

Open the local URL printed by Gradio, usually `http://127.0.0.1:7860`.

## Command-Line Options

Run the complete StudyMate chat:

```powershell
python studymate.py
```

Run the simple keyword-search demo:

```powershell
python search_notes.py
```

Run the semantic-search demo:

```powershell
python semantic_search.py
```

Run the evaluation questions:

```powershell
python evaluate.py
```

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

## How It Works

1. `study_notes.txt` is read and split into sentences.
2. The sentences and the student's question are converted into embeddings.
3. Semantic similarity finds the most relevant sentences.
4. A first Ollama prompt checks whether those sentences answer the question.
5. A second Ollama prompt creates a short answer from those sentences only.
6. The app returns both the answer and the supporting notes.

## How to Add More Study Notes

1. Open `data/study_notes.txt`.
2. Add complete sentences.
3. Save the file.
4. Restart the application.

Do not replace a sentence with only a word or heading. The retriever works with
complete sentences and punctuation is used to split the file.
