from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from app.embeddings.base import (
    EmbeddingProvider
)


class MiniLMEmbedding(
    EmbeddingProvider
):

    def get_embedding_model(self):

        return HuggingFaceEmbeddings(
            model_name=
            "sentence-transformers/all-MiniLM-L6-v2"
        )