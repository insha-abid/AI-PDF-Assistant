
  
import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
st.set_page_config(
    page_title="AI PDF Assistant",
    page_icon="📄"
)
st.markdown("""
<style>
    .stApp {
        background-color: #f4f7fb;
    }

    h1 {
        color: #17365d;
        text-align: center;
        font-weight: 700;
    }

    h2, h3 {
        color: #24527a;
    }

    .stButton button {
        background-color: #24527a;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
    }

    .stTextInput input {
        border-radius: 8px;
    }

    [data-testid="stFileUploader"] {
        background-color: white;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #dce5ef;
    }
</style>
""", unsafe_allow_html=True)
if not groq_api_key:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

llm = ChatGroq(
    api_key=groq_api_key,
    model="openai/gpt-oss-20b",
    temperature=0
)
st.title("📚 AI PDF Assistant")

st.markdown(
    """
    <p style="text-align:center; color:#64748b; font-size:17px;">
        Your smart document assistant — upload a PDF,
        ask questions, and get AI-powered answers.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()
with st.sidebar:
    st.title("📄 About Project")

    st.write(
        "AI PDF Assistant allows users to upload "
        "PDF documents and ask questions using AI."
    )

    st.divider()

    st.subheader("🛠️ Technologies Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• LangChain")
    st.write("• FAISS")
    st.write("• HuggingFace")
    st.write("• Groq AI")

    st.divider()

    st.caption("Developed as a Generative AI Project")
    st.subheader("📤 Upload Your PDF")
st.write("Choose a PDF document to start chatting with it.")
uploaded_file = st.file_uploader(
    "Upload your PDF file",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    st.success("PDF uploaded successfully!")

    st.write("File name:", uploaded_file.name)
    st.write("Total pages:", len(reader.pages))

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()

        if page_text and page_text.strip():
            pages.append({
                "page": page_number,
                "text": page_text
            })

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = []

    for page in pages:
        page_chunks = splitter.split_text(page["text"])

        for chunk in page_chunks:
            chunks.append({
                "page": page["page"],
                "text": chunk
            })

    st.subheader("PDF Processing Results")

    st.write("Total text chunks:", len(chunks))

    if chunks:
        st.subheader("First Chunk Preview")

        st.write("Page number:", chunks[0]["page"])

        st.text_area(
            "Chunk Text",
            chunks[0]["text"],
            height=250
        )   
        documents = [
            Document(
                page_content=chunk["text"],
                metadata={"page": chunk["page"]}
            )
            for chunk in chunks
        ]

        with st.spinner("Creating FAISS vector database..."):

            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )

            vector_store = FAISS.from_documents(
                documents,
                embeddings
            )

        st.success("FAISS Vector Database created successfully!")

        question = st.text_input("Ask a question about your PDF:")

        if question:
            results = vector_store.similarity_search(question, k=3)

            context = "\n\n".join(
                [
                    f"Page {result.metadata['page']}:\n{result.page_content}"
                    for result in results
                ]
            )

            prompt = f"""
            Answer the question using only the context provided below.

            If the answer is not available in the context,
            clearly say that the PDF does not provide this information.

            Context:
            {context}

            Question:
            {question}
            """

            with st.spinner("AI is generating your answer..."):
                response = llm.invoke(prompt)

     
            st.subheader("AI Answer")
            st.write(response.content)

            st.subheader("Source Pages")

            source_pages = sorted(
                set(result.metadata["page"] for result in results)
            )

            for page in source_pages:
                st.write(f"📄 Page {page}")

    else:
        st.warning("No readable text found in this PDF.")
      
    