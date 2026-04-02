# RAG Hallucination Reducer

A production-ready AI web application that minimizes hallucinations in LLMs using Retrieval-Augmented Generation (RAG).

## 🚀 Features
- **Grounded Answer Generation**: Uses OpenAI's LLM with context retrieval.
- **Efficient Retrieval**: Uses FAISS and Sentence Transformers (all-MiniLM-L6-v2) for fast semantic search.
- **Hallucination Detection**: Comparison between answer and context to assign grounding scores.
- **Future Dashboard**: A modern, glassmorphism-themed UI with smooth animations.

## 📦 Project Structure
- `backend/`: FastAPI server with RAG logic.
- `frontend/`: React + Vite dashboard.

## 🛠️ Setup Instructions

### 1. Backend Setup
1. Open a terminal and navigate to the `backend/` directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your OpenAI API Key in an environment variable or create a `.env` file in the `backend/` folder:
   ```env
   OPENAI_API_KEY=sk-your-key-here
   ```
4. Run the FastAPI server:
   ```bash
   python main.py
   ```
   The API will be available at `http://localhost:8000`.

### 2. Frontend Setup
1. Open a new terminal and navigate to the `frontend/` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
4. Open the URL provided (default: `http://localhost:5173`).

---
Built with Antigravity AI logic.
