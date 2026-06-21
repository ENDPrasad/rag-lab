from app.embeddings.minilm import MiniLMEmbedding
from app.embeddings.bge import BGEEmbedding


class EmbeddingFactory:

    @staticmethod
    def get(name: str):

        mappings = {
            "minilm": MiniLMEmbedding,
            "bge": BGEEmbedding,
        }

        return mappings[name]()