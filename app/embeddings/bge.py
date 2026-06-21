from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from app.embeddings.base import (
    EmbeddingProvider
)


class BGEEmbedding(
    EmbeddingProvider
):

    def get_embedding_model(self):

        return HuggingFaceEmbeddings(
            model_name=
            "BAAI/bge-small-en-v1.5"
        )