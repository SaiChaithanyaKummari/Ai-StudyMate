
import gradio as gr
from studymate import ask_studymate


def chat(question, history):
    if not question.strip():
        return "Please enter a question."

    try:
        context, answer = ask_studymate(question)

        if context:
            sources = "\n".join(
                f"- {item['text']} "
                f"(Similarity: {item['score']:.3f})"
                for item in context
            )
        else:
            sources = "No relevant notes were found."

        return (
            f"### Answer\n{answer}\n\n"
            f"### Supporting notes\n{sources}"
        )

    except Exception as error:
        return f"Something went wrong: {error}"


demo = gr.ChatInterface(
    fn=chat,
    title="📚 AI StudyMate",
    description=(
        "Ask questions about your study notes. "
        "Powered by semantic search, RAG, and a local Qwen model."
    ),
    examples=[
        "What is supervised learning?",
        "What is RAG?",
        "What is unsupervised learning?",
        "Who created Python?",
    ],
)

if __name__ == "__main__":
    demo.launch()
