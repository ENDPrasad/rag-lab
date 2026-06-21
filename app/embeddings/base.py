from abc import ABC
from abc import abstractmethod


class EmbeddingProvider(ABC):

    @abstractmethod
    def get_embedding_model(self):
        pass