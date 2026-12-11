# 📄 AI PDF Assistant

An AI-powered PDF Question Answering application that allows users to upload PDF documents and ask questions about their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate answers using Groq AI.

## ✨ Features

- Upload PDF documents.
- Extract text from PDF files.
- Split text into smaller chunks.
- Generate embeddings using HuggingFace.
- Store document embeddings in a FAISS vector database.
- Retrieve relevant information using semantic search.
- Generate AI-powered answers using Groq LLM.
- Display source page references for answers.
- User-friendly interface built with Streamlit.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- FAISS
- HuggingFace Sentence Transformers
- Groq AI
- PyPDF

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/insha-abid/AI-PDF-Assistant.git
cd AI-PDF-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install streamlit pypdf langchain langchain-community langchain-text-splitters langchain-huggingface langchain-groq faiss-cpu sentence-transformers python-dotenv
```

### 5. Configure Groq API Key

Create a `.env` file in the project folder and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own Groq API key. Never share or upload your API key.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

## 🚀 How to Use

1. Open the application in your browser.
2. Upload a PDF document.
3. Wait for the FAISS vector database to be created.
4. Enter a question related to your PDF.
5. Get an AI-generated answer.
6. View the source pages used to generate the answer.

## 👩‍💻 Developer

**Insha Abid**

Generative AI Project

## 📜 License

This project is created for educational purposes.
