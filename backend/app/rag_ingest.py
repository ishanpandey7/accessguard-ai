from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma

import os


DOCUMENTS_PATH = "documents"

VECTORSTORE_PATH = "vectorstore"


documents = []

for file in os.listdir(DOCUMENTS_PATH):

    if file.endswith(".pdf"):

        loader = PyPDFLoader(
            os.path.join(DOCUMENTS_PATH, file)
        )

        documents.extend(
            loader.load()
        )


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(
    documents
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory=VECTORSTORE_PATH
)

db.persist()

print("Vector database created")
