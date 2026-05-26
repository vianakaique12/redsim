from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from os import urandom

from domain.crypto_interface import CryptoProvider


class AESGCMCrypto(CryptoProvider):
    def __init__(self, key: bytes):
        if len(key) not in (16, 24, 32):
            raise ValueError("AES-GCM key must be 16, 24, or 32 bytes")
        self.key = key

    def encrypt(self, data: bytes) -> bytes:
        aesgcm = AESGCM(self.key)
        nonce = urandom(12)
        return nonce + aesgcm.encrypt(nonce, data, None)

    def decrypt(self, token: bytes) -> bytes:
        if len(token) < 13:
            raise ValueError("Invalid encrypted token")
        aesgcm = AESGCM(self.key)
        nonce = token[:12]
        ciphertext = token[12:]
        return aesgcm.decrypt(nonce, ciphertext, None)
