from langchain_community.vectorstores import Chroma

from langchain_huggingface import HuggingFaceEmbeddings


VECTORSTORE_PATH = "vectorstore"


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


db = Chroma(
    persist_directory=VECTORSTORE_PATH,
    embedding_function=embeddings
)


def search_documents(query):

    results = db.similarity_search(
        query,
        k=3
    )

    context = ""

    for result in results:

        context += result.page_content + "\n\n"

    return context
