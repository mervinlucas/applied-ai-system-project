
"""
Gemini client wrapper used by DocuBot.
"""

import os
from google import genai

GEMINI_MODEL_NAME = "gemini-flash-lite-latest"


class GeminiClient:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "Missing GEMINI_API_KEY environment variable."
            )

        self.client = genai.Client(api_key=api_key)

    def naive_answer_over_full_docs(self, query, all_text):
        prompt = f"""
You are a documentation assistant.

Use the full documentation below to answer the developer question.
Do not invent information. If the answer is not supported, say you do not know.

Documentation:
{all_text}

Developer question:
{query}
"""

        try:
            response = self.client.models.generate_content(
                model=GEMINI_MODEL_NAME,
                contents=prompt
            )
            return (response.text or "").strip()
        except Exception as e:
            return f"Unable to generate an answer. ({type(e).__name__}: {e})"

    def answer_from_snippets(self, query, snippets):

        if not snippets:
            return "I do not know based on the docs I have."

        context_blocks = []

        for filename, text in snippets:
            block = f"File: {filename}\n{text}\n"
            context_blocks.append(block)

        context = "\n\n".join(context_blocks)

        prompt = f"""
You are a cautious documentation assistant helping developers understand a codebase.

Answer using only the provided snippets.
Do not invent functions, endpoints, or configuration values.

Snippets:
{context}

Developer question:
{query}

If the snippets do not provide enough evidence, reply exactly:
"I do not know based on the docs I have."

When answering, briefly mention which files you relied on.
"""

        try:
            response = self.client.models.generate_content(
                model=GEMINI_MODEL_NAME,
                contents=prompt
            )
            return (response.text or "").strip()
        except Exception as e:
            return f"API error — could not generate answer. ({type(e).__name__}: {e})"
