from qdrant_client import (
    QdrantClient
)

from langchain_qdrant import (
    QdrantVectorStore
)


class QdrantStore:

    def create_store(
        self,
        documents,
        embeddings
    ):

        return QdrantVectorStore.from_documents(
            documents=documents,
            embedding=embeddings,
            location=":memory:",
            collection_name="rag_lab",
        )