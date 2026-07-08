# ResumeIQ 🎯

An AI-powered resume analyser that evaluates how well an applicant fits a job role. Upload your resume and a job description to instantly receive a match score, skill gap analysis, and tailored interview Q&A — all powered by a custom-built RAG pipeline.


## Features

- 📄 **Resume Parsing** — Extracts and processes text from any PDF resume
- 🔍 **Semantic Search** — Retrieves the most relevant resume sections for a given job description
- 📊 **Match Score** — Rates how well your profile fits the role
- ⚠️ **Skill Gap Analysis** — Identifies what's missing and what you bring to the table
- 💬 **Interview Q&A** — Generates role-specific interview questions with model answers based on your resume


## Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| API | FastAPI | REST endpoints |
| PDF Parsing | PyMuPDF | Extract text from resume PDFs |
| Chunking | Custom Python | Split text with overlap for better retrieval |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`) | Convert chunks to vectors |
| Vector Store | ChromaDB | Store and retrieve relevant chunks semantically |
| LLM | Claude API (`claude-sonnet-4-6`) | Generate match score, gaps, and interview Q&A |


## How to Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/ResumeIQ.git
cd ResumeIQ


**2. Create and activate a virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up your API key**

Create a `.env` file in the root folder:
```
ANTHROPIC_API_KEY=your_api_key_here
```

**5. Run the server**
```bash
uvicorn main:app --reload
```

**6. Open the interactive API docs**

Go to `http://127.0.0.1:8000/docs` in your browser.


## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload-resume` | Upload your resume as a PDF |
| POST | `/upload-jd` | Submit the job description as text |
| POST | `/query` | Ask a question and get AI-powered analysis |

---

## Project Structure

```
ResumeIQ/
├── main.py          # FastAPI app and endpoints
├── uploads/         # Stores uploaded resume and JD
├── database/        # ChromaDB persistent storage
├── .env             # API key (not committed to Git)
└── requirements.txt
```

---

*Built from scratch as a portfolio project — no LangChain, no shortcuts.*
