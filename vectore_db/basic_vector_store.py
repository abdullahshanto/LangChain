"""A simple LangChain vector store example using Gemini and Chroma."""

# First install the packages listed in requirements.txt.
# Put this in a .env file beside this script:
# GOOGLE_API_KEY=your_google_api_key

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()  # Reads GOOGLE_API_KEY from the .env file.

# Gemini converts text into embeddings (vectors).
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Chroma stores the documents and their vectors on your computer.
vector_store = Chroma(
    collection_name="ipl_players",
    embedding_function=embeddings,
    persist_directory="my_chroma_db",
)

# Each Document has text and optional metadata.
documents = [
    Document(
        page_content="Jasprit Bumrah is a fast bowler known for yorkers.",
        metadata={"team": "Mumbai Indians"},
    ),
    Document(
        page_content="Ravindra Jadeja is an all-rounder who bats and bowls.",
        metadata={"team": "Chennai Super Kings"},
    ),
]

# Add documents to the vector store.
vector_store.add_documents(documents, ids=["bumrah", "jadeja"])

# Search by meaning, not just exact words.
results = vector_store.similarity_search("Who is a bowler?", k=2)

for document in results:
    print(document.page_content)
    print("Team:", document.metadata["team"])