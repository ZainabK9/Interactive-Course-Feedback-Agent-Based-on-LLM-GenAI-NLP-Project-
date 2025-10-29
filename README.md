# Research Project: Interactive-Course-Feedback-Agent-Based-on-LLM-GenAI-NLP-Project-
A Discord chatbot that analyzes and summarizes feedback using ChromaDB and LangChain. Tech: Python, FastAPI, OpenAI API, ChromaDB, LangChain

## Installation

**Python Version:** Python 3.13.2 (recommended)

1. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your API keys in the `project.env` file:
   - Discord API Key
   - OpenAI API Key

---

## Commands Overview

The following commands are available to the server owner (teacher) and can be triggered by typing them in the main Discord server chat.

## Available Commands

### `!feedback`
**Usage:** `!feedback <lecture_id> [custom_questions]`

**Examples:**
```
!feedback week1
!feedback week1 How was today's pacing?; Any unclear slides?
```

**Description:**
Starts the feedback collection for a specific lecture. The bot will reach out to students via direct, private messages. All conversations are stored in the database. Students can reply directly to the bot in their private Discord messages without needing to use any commands.

---

### `!summarize_feedback`
**Usage:** `!summarize_feedback <lecture_id>`

**Example:**
```
!summarize_feedback week1
```

**Description:**
Retrieves and summarizes the feedback for the specified lecture. The summary is structured by classifying students' feedback into the following categories:
- Complaint
- Suggestion  
- Praise
- Constructive Criticism

---

### `!ask_feedback`
**Usage:** `!ask_feedback <lecture_id> <question>`

**Example:**
```
!ask_feedback week1 What did students say about pacing?
```

**Description:**
Queries the collected feedback for a specific lecture and answers the embedded question based on the given feedback using a RAG (Retrieval-Augmented Generation) approach.

---

### `!export_feedback`
**Usage:** `!export_feedback [lecture_id]`

**Examples:**
```
!export_feedback week1
!export_feedback
```

**Description:**
Exports feedback data as a CSV file sent via direct message to the teacher. If a `lecture_id` is provided, only feedback for that specific lecture is exported. If no `lecture_id` is specified, feedback for all lectures in the database is exported. The export includes collected feedback and metadata.
