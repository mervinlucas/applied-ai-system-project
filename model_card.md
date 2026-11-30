# DocuBot Model Card

## 1. System Overview

**What is DocuBot trying to do?**

DocuBot helps users find answers to questions using project documentation. It retrieves relevant information from documents and can use Gemini to create answers based on that information.

**What inputs does DocuBot take?**

- A user's question
- Markdown and text documents inside the `docs` folder
- Gemini API key stored in the `.env` file

**What outputs does DocuBot produce?**

It can display relevant document snippets or generate an answer using Gemini. If it cannot find enough relevant information, it should say it does not know based on the available documents.

---

## 2. Retrieval Design

**How does your retrieval system work?**

DocuBot creates an index by breaking document text into individual words and connecting each word to the documents where it appears. For retrieval, it splits documents into sections using Markdown headings. It compares the words in the user's question with the words in each section and gives each section a relevance score based on how many words overlap. Common words are removed, and sections need a score of at least 2 to be included. The system sorts the results by score and returns up to three snippets.

**What tradeoffs did you make?**

I chose a simple keyword-based approach because it is fast and easy to understand. However, it does not always understand the meaning behind a question. It can miss relevant information or retrieve sections that contain similar words but do not fully answer the question.

---

## 3. Use of the LLM (Gemini)

**When does DocuBot call the LLM and when does it not?**

- **Naive LLM mode:** Sends the question and full documentation to Gemini without retrieving specific sections first.
- **Retrieval only mode:** Finds relevant document sections and displays them without calling Gemini.
- **RAG mode:** Retrieves relevant sections and sends them to Gemini to generate an answer based on the retrieved information.

**What instructions do you give the LLM to keep it grounded?**

The LLM is instructed to use only the provided document snippets, avoid making up information, and say "I do not know based on the docs I have" when the answer is not supported. It should also identify the source files when providing information.

---

## 4. Experiments and Comparisons

| Query | Naive LLM: helpful or harmful? | Retrieval only: helpful or harmful? | RAG: helpful or harmful? | Notes |
|---|---|---|---|---|
| Where is the auth token generated? | Harmful | Partially helpful | Harmful | Naive asked for more context. Retrieval found the environment variables section but missed the exact function. RAG refused to answer. |
| How do I connect to the database? | Partially helpful | Not tested separately | Not tested | Naive gave general database connection suggestions, including using DATABASE_URL. |
| Which endpoint lists all users? | Partially helpful | Helpful in an earlier retrieval test | Not tested | Naive guessed possible endpoints. Retrieval found the API documentation showing GET /api/users. |
| How does a client refresh an access token? | Not tested | Not tested | Not tested | This query still needs to be tested. |

**What patterns did you notice?**

- Naive LLM can sound confident and give reasonable-looking answers, but it may guess information that is not actually supported by the documentation.
- Retrieval only is useful because it shows the actual document sections instead of generating an answer. However, it can return incomplete or irrelevant information.
- RAG can be better when retrieval finds the correct information because Gemini can turn the snippets into a clearer answer. However, it can also refuse to answer when retrieval misses the relevant section.

---

## 5. Failure Cases and Guardrails

**Describe at least two concrete failure cases you observed.**

**Failure case 1:**

- Question: Where is the auth token generated?
- What happened: Naive LLM said it did not have the codebase or documentation and asked for more information.
- What should have happened: It should have used the available documentation to identify the `generate_access_token` function in `auth_utils.py`.

**Failure case 2:**

- Question: What is the weather today?
- What happened: Retrieval initially returned unrelated API and setup documentation.
- What should have happened: It should have returned "I do not know based on these docs I have" because the documentation does not contain weather information. I improved the retrieval system by adding stop words and a minimum relevance score.

**When should DocuBot say "I do not know based on the docs I have"?**

It should say this when the documents do not contain information that answers the question, such as asking about the weather or asking about a feature that is not documented. It should also refuse when the retrieved sections do not provide enough evidence to answer confidently.

**What guardrails did you implement?**

I added a minimum relevance score of 2, removed common question words from retrieval scoring, limited results to three snippets, and added a fallback response when no relevant sections are found. RAG is also instructed not to make up answers when the documentation does not support them.

---

## 6. Limitations and Future Improvements

**Current limitations**

1. Keyword matching does not always understand the meaning or context of a question.
2. Retrieval can miss relevant sections or return unrelated information.
3. Gemini can refuse to answer even when the documentation contains the answer if retrieval does not find the right section.

**Future improvements**

1. Use semantic search or embeddings to find information based on meaning instead of only matching words.
2. Improve relevance scoring so the most useful document sections appear first.
3. Add more testing with different questions to improve retrieval accuracy and answer reliability.

---

## 7. Responsible Use

**Where could this system cause real world harm if used carelessly?**

DocuBot could cause problems if someone trusts an incorrect answer, especially when dealing with security settings, authentication, or database information. It could also leave out important details if the retrieval system misses a relevant section. Developers should not assume every answer is correct just because it comes from an LLM.

**What instructions would you give real developers who want to use DocuBot safely?**

- Always verify important answers against the original documentation.
- Do not allow the LLM to invent information when the documents do not provide an answer.
- Test the system with questions that should have answers and questions that should be refused.
- Keep API keys and other sensitive information secure.

---

## 8. AI Collaboration and Reflection

**How did I collaborate with AI during this project?**

I used AI to help debug issues, improve retrieval, organize the project, and create documentation. It helped me understand how different parts of the RAG system work together and identify areas where the system could be more reliable.

**One AI suggestion I accepted:**

I accepted the suggestion to improve retrieval by removing common words and adding a minimum relevance score. This helped prevent irrelevant document sections from being returned when users asked questions.

**One AI suggestion I rejected or changed:**

I decided not to implement semantic search using embeddings for this project. Although it could improve retrieval accuracy, I kept the existing keyword-based approach because it was simpler and more manageable within the project scope.

**What surprised me during reliability testing?**

I was surprised that the system could retrieve relevant information but still fail to generate the correct answer. I also noticed that a 75% retrieval hit rate does not guarantee that the final answers will always be accurate.

**What did I learn?**

I learned that building an AI system involves more than connecting a language model to an application. Retrieval quality, testing, error handling, and responsible AI practices all affect how reliable the final system is.