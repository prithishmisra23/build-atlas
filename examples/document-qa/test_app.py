import json
import tempfile
import unittest
from pathlib import Path

from app import Chunk, Retriever, answer_question, chunk_text, load_corpus, run_evaluation


class DocumentQATests(unittest.TestCase):
    def test_chunking_preserves_overlap_and_source(self):
        chunks = chunk_text("notes.md", "one two three four five six", max_words=4, overlap=1)
        self.assertEqual(len(chunks), 2)
        self.assertEqual(chunks[0].source, "notes.md")
        self.assertIn("four", chunks[1].text)

    def test_invalid_chunk_configuration(self):
        with self.assertRaises(ValueError):
            chunk_text("x.md", "words", max_words=3, overlap=3)

    def test_retrieval_ranks_relevant_source(self):
        retriever = Retriever([
            Chunk("security.md", "security-001", "Rate limiting protects an API from excessive requests."),
            Chunk("garden.md", "garden-001", "Tomatoes need sunlight and regular watering."),
        ])
        results = retriever.search("How does rate limiting protect an API?")
        self.assertEqual(results[0].source, "security.md")

    def test_unknown_question_abstains(self):
        retriever = Retriever([Chunk("a.md", "a-001", "A database stores records.")])
        result = answer_question(retriever, "What is the moon made of?", threshold=0.15)
        self.assertTrue(result["abstained"])
        self.assertEqual(result["sources"], [])

    def test_supported_answer_has_citation(self):
        retriever = Retriever([Chunk("security.md", "security-001", "Rate limiting controls request volume. It protects service availability.")])
        result = answer_question(retriever, "What does rate limiting control?", threshold=0.01)
        self.assertFalse(result["abstained"])
        self.assertEqual(result["sources"][0]["source"], "security.md")
        self.assertTrue(result["sources"][0]["chunk_id"])

    def test_load_corpus_and_evaluation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus = root / "corpus"
            corpus.mkdir()
            (corpus / "network.md").write_text("A router forwards packets between networks.", encoding="utf-8")
            (corpus / "storage.md").write_text("A database stores structured records.", encoding="utf-8")
            dataset = root / "questions.json"
            dataset.write_text(json.dumps([
                {"id": "q1", "question": "What forwards packets between networks?", "expected_source": "network.md"},
                {"id": "q2", "question": "What is the chemical composition of Mars?", "expected_source": None}
            ]), encoding="utf-8")
            report = run_evaluation(Retriever(load_corpus(corpus)), dataset, threshold=0.01)
            self.assertEqual(report["total"], 2)
            self.assertEqual(report["passed"], 2)


if __name__ == "__main__":
    unittest.main()
