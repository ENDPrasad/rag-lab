from app.chunkers.recursive_chunker import (
    create_chunks
)


class IngestionPipeline:

    def ingest(
        self,
        text,
        embedding_provider,
        vector_store_provider,
        chunk_size,
        overlap,
    ):

        chunks = create_chunks(
            text,
            chunk_size,
            overlap,
        )

        embeddings = (
            embedding_provider
            .get_embedding_model()
        )

        vector_store = (
            vector_store_provider
            .create_store(
                chunks,
                embeddings
            )
        )

        return vector_store