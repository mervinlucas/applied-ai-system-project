# DocuBot — Applied AI System

## Project Summary

DocuBot is a Retrieval-Augmented Generation (RAG) system that answers questions using project documentation. It retrieves relevant document sections and provides them to a language model to generate answers grounded in the available information.

## Original Project

This project extends the original **DocuBot Tinker Activity** from Module 4. The original project demonstrated how to use document retrieval and an LLM to answer questions about technical documentation.

The extended system adds retrieval evaluation, an architecture diagram, and reliability testing to improve transparency and demonstrate how well the system retrieves relevant information.

## Features

- Retrieval-Augmented Generation (RAG)
- Document-based question answering
- Three operating modes:
  - Naive LLM (no retrieval)
  - Retrieval only
  - RAG (retrieval + LLM)
- Retrieval evaluation script
- Documentation-based answers
- Unknown-answer handling

## Architecture Overview

The system follows this process:

1. The user submits a question.
2. DocuBot searches the available documentation.
3. Relevant document sections are retrieved.
4. The retrieved information is passed to the language model.
5. The model generates an answer based on the documentation.
6. The system returns the answer to the user.

The architecture diagram is available in `diagrams/architecture.mmd`.

## Project Structure

```text
.
├── assets/
├── diagrams/
│   └── architecture.mmd
├── docs/
├── dataset.py
├── docubot.py
├── evaluation.py
├── llm_client.py
├── main.py
├── model_card.md
├── requirements.txt
└── README.md
```

## Setup Instructions

Clone the repository:

```bash
git clone https://github.com/mervinlucas/applied-ai-system-project.git
cd applied-ai-system-project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 main.py
```

Run the retrieval evaluation:

```bash
python3 evaluation.py
```

## Sample Interactions

### Example 1: Authentication

**Input:**
```text
Where is the auth token generated?
```

**Output:**
```text
I do not know based on the docs I have.
```

### Example 2: Database Connection

**Input:**
```text
How do I connect to the database?
```

**Output:**
```text
You can configure the database using the
DATABASE_URL environment variable.

If omitted, the application uses a local
SQLite database file.
```

### Example 3: API Endpoint

**Input:**
```text
Which endpoint lists all users?
```

**Output:**
```text
The endpoint that lists all users is
GET /api/users.
```

## Design Decisions

RAG was selected because it allows the language model to use relevant documentation instead of relying entirely on its general knowledge.

The system also includes a retrieval-only mode to help evaluate document retrieval separately from language generation.

An additional decision was to allow the system to respond that it does not know when the documentation does not provide enough information. This helps reduce unsupported answers.

## Testing and Reliability

The retrieval evaluation was run using:

```bash
python3 evaluation.py
```

**Results:**

- Total queries: 8
- Successful retrievals: 6
- Failed retrievals: 2
- Hit rate: 0.75 (75%)

The system successfully retrieved relevant documentation for authentication, API endpoints, and token refresh questions.

Some retrieval issues occurred with database connection questions and questions where the documentation did not contain relevant information.

The RAG application was also tested using eight sample questions. It successfully generated several documentation-based answers and returned unknown responses when it could not provide an answer.

## Reflection

This project helped me understand how retrieval and language models can work together to answer questions using specific information. I also learned that getting an answer from an LLM does not necessarily mean the answer is accurate. Testing retrieval performance and handling missing information are important parts of building a reliable AI system.