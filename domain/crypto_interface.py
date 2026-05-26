from abc import ABC, abstractmethod


class CryptoProvider(ABC):
    @abstractmethod
    def encrypt(self, data: bytes) -> bytes:
        raise NotImplementedError

    @abstractmethod
    def decrypt(self, data: bytes) -> bytes:
        raise NotImplementedError
