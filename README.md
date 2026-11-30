# AI Intern Assignment

A Python-based AI intern take-home assignment covering data cleaning, NLP preprocessing, API integration, error handling, prompt engineering, and Retrieval-Augmented Generation (RAG) concepts.

## Project Overview

This project demonstrates fundamental Python programming skills, data processing, API communication, error handling, and an understanding of basic AI safety and RAG workflows.

## Project Structure

```text
AI-Intern-Assignment/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── README.md
├── requirements.txt
└── .venv/
```

## Part 1: Python Data Cleaning and NLP

Implemented in `task1_nlp_cleaner.py`.

### Features

- Removes duplicate and invalid support tickets.
- Removes HTML tags from ticket queries.
- Normalizes whitespace.
- Converts text to lowercase.
- Tokenizes text.
- Removes common English stopwords.
- Applies basic suffix-based stemming.
- Calculates ticket counts by category.
- Identifies the five most frequent keywords.
- Saves processed tickets to JSON.

### Output

The cleaned and tokenized tickets are saved to:

`data/cleaned_tickets.json`

### Run

```bash
python task1_nlp_cleaner.py
```

## Part 2: API Integration and Error Handling

Implemented in `task2_api_client.py`.

### API Used

[JSONPlaceholder](https://jsonplaceholder.typicode.com/posts)

### Features

- Retrieves data using HTTP GET requests.
- Uses a 10-second timeout.
- Retrieves the first five posts.
- Transforms API responses into structured documents.
- Calculates document word counts.
- Handles HTTP errors, connection errors, timeouts, and request failures.
- Uses fallback mock documents when the API is unavailable.
- Logs important events and errors.

### Document Structure

Each transformed document contains:

- `doc_id`
- `title`
- `content`
- `word_count`

### Run

```bash
python task2_api_client.py
```

## Part 3: Prompt Engineering and RAG

Documented in `ANSWERS.md`.

This section covers:

- Designing a grounded HR FAQ assistant.
- System prompts and user prompt templates.
- Controlling hallucinations.
- Temperature and top-p.
- Document chunking strategies.
- Chunk overlap.
- Prompt injection awareness.
- Practical AI security guardrails.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/guptakumarsandip/AI-Intern-Assignment.git
```

### 2. Navigate into the project directory

```bash
cd AI-Intern-Assignment
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the scripts

```bash
python task1_nlp_cleaner.py
```

```bash
python task2_api_client.py
```

## Technologies Used

- Python
- Regular Expressions (`re`)
- JSON
- `collections.Counter`
- `pathlib`
- Requests
- Logging
- Basic NLP preprocessing techniques
- API integration
- Prompt engineering
- RAG concepts

## Testing

The project was tested for:

- Support ticket cleaning and validation.
- Duplicate removal.
- Text preprocessing and stemming.
- Category frequency analysis.
- Keyword frequency analysis.
- Successful API requests.
- HTTP error handling.
- Connection failure handling.
- Fallback mock document generation.

## Author

Sandip Gupta

AI Intern Take-Home Assignment
