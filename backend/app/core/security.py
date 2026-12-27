"""BYOK vault encryption for Shadow Garden."""
from cryptography.fernet import Fernet
from app.core.config import settings

_cipher = Fernet(settings.ENCRYPTION_KEY.encode())


def encrypt_key(api_key: str) -> str:
    """Encrypt a BYOK key before storing in the vault."""
    return _cipher.encrypt(api_key.encode()).decode()


def decrypt_key(encrypted_key: str) -> str:
    """Decrypt a BYOK key for model invocation."""
    return _cipher.decrypt(encrypted_key.encode()).decode()
