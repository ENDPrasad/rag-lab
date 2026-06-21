from abc import ABC
from abc import abstractmethod


class VectorStoreProvider(ABC):

    @abstractmethod
    def create_store(
        self,
        documents,
        embeddings
    ):
        pass