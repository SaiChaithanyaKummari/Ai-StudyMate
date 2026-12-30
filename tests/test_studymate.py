import unittest
from unittest.mock import patch

from studymate import ask_studymate, retrieve_notes


class StudyMateTests(unittest.TestCase):
    def test_retrieve_notes_finds_rag_note(self):
        results = retrieve_notes("What is RAG?")

        self.assertTrue(results)
        self.assertTrue(
            any("Retrieval-Augmented Generation" in item["text"] for item in results)
        )

    def test_unrelated_question_is_rejected(self):
        context, answer = ask_studymate("Who created Python?")

        self.assertEqual(
            answer,
            "The study notes do not contain enough information to answer this question.",
        )

    @patch("studymate.chat_with_ollama")
    def test_answer_is_generated_from_notes(self, mock_chat):
        mock_chat.side_effect = [
            "YES",
            "RAG retrieves relevant information before generating an answer.",
        ]

        context, answer = ask_studymate("What is RAG?")

        self.assertTrue(context)
        self.assertIn("retrieves", answer.lower())


if __name__ == "__main__":
    unittest.main()
