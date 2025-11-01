from abc import ABC, abstractmethod

class Generator(ABC):
    @abstractmethod
    def generate(rows: int, columns: int) -> list:
        raise NotImplementedError()