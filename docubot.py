
"""
Core DocuBot class responsible for:
- Loading documents from the docs/ folder
- Building a simple retrieval index
- Retrieving relevant snippets
- Supporting retrieval only answers
- Supporting RAG answers when paired with Gemini
"""

import os
import glob
import re


class DocuBot:
    def __init__(self, docs_folder="docs", llm_client=None):
        self.docs_folder = docs_folder
        self.llm_client = llm_client
        self.documents = self.load_documents()
        self.index = self.build_index(self.documents)

    def load_documents(self):
        docs = []
        pattern = os.path.join(self.docs_folder, "*.*")
        for path in glob.glob(pattern):
            if path.endswith(".md") or path.endswith(".txt"):
                with open(path, "r", encoding="utf8") as f:
                    text = f.read()
                filename = os.path.basename(path)
                docs.append((filename, text))
        return docs

    def build_index(self, documents):
        index = {}
        for filename, text in documents:
            words = re.findall(r"\b\w+\b", text.lower())
            for word in words:
                if word not in index:
                    index[word] = []
                if filename not in index[word]:
                    index[word].append(filename)
        return index


    def score_document(self, query, text):
        query_words = set(re.findall(r"\b\w+\b", query.lower()))
        text_words = set(re.findall(r"\b\w+\b", text.lower()))
        return len(query_words.intersection(text_words))

    def retrieve(self, query, top_k=3):
        results = []
        stop_words = {"the", "is", "a", "an", "what", "where", "how", "which", "today"}

        query_words = set(re.findall(r"\b\w+\b", query.lower())) - stop_words

        for filename, text in self.documents:
            sections = re.split(r"\n(?=##? )", text)

            for section in sections:
                score = self.score_document(
                    " ".join(query_words), section
                )

                if score >= 2:
                    results.append((filename, section, score))

        results.sort(key=lambda item: item[2], reverse=True)

        if not results:
            return []

        return [(filename, section) for filename, section, score in results[:top_k]]

    def answer_retrieval_only(self, query, top_k=3):
        snippets = self.retrieve(query, top_k=top_k)

        if not snippets:
            return "I do not know based on these docs."

        formatted = []
        for filename, text in snippets:
            formatted.append(f"[{filename}]\n{text}\n")

        return "\n---\n".join(formatted)

    def answer_rag(self, query, top_k=3):
        if self.llm_client is None:
            raise RuntimeError(
                "RAG mode requires an LLM client. Provide a GeminiClient instance."
            )

        snippets = self.retrieve(query, top_k=top_k)

        if not snippets:
            return "I do not know based on these docs."

        return self.llm_client.answer_from_snippets(query, snippets)

    def full_corpus_text(self):
        return "\n\n".join(text for _, text in self.documents)
