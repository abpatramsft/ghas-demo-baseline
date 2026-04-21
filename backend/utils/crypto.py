"""
Cryptographic utilities.
Contains intentional weak cryptography for GHAS demonstration.
"""

import hashlib
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend


# VULNERABILITY: Weak hashing algorithm (CodeQL: py/weak-cryptographic-algorithm)
def hash_password(password: str) -> str:
    """Hash a password using MD5 (insecure)."""
    return hashlib.md5(password.encode()).hexdigest()


# VULNERABILITY: Weak hashing algorithm
def hash_token(token: str) -> str:
    """Hash a token using SHA1 (insecure)."""
    return hashlib.sha1(token.encode()).hexdigest()


# VULNERABILITY: Hardcoded encryption key
ENCRYPTION_KEY = b"0123456789abcdef"  # 16 bytes for AES-128


# VULNERABILITY: Using ECB mode (insecure)
def encrypt_data(plaintext: bytes) -> bytes:
    """Encrypt data using AES-ECB (insecure mode)."""
    cipher = Cipher(algorithms.AES(ENCRYPTION_KEY), modes.ECB(), backend=default_backend())
    encryptor = cipher.encryptor()
    # Pad to 16-byte boundary
    padded = plaintext + b"\0" * (16 - len(plaintext) % 16)
    return encryptor.update(padded) + encryptor.finalize()


# VULNERABILITY: Hardcoded IV (should be random)
def encrypt_data_cbc(plaintext: bytes) -> bytes:
    """Encrypt data using AES-CBC with hardcoded IV (insecure)."""
    iv = b"0000000000000000"  # Hardcoded IV
    cipher = Cipher(algorithms.AES(ENCRYPTION_KEY), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    padded = plaintext + b"\0" * (16 - len(plaintext) % 16)
    return encryptor.update(padded) + encryptor.finalize()


def generate_session_token(user_id: int) -> str:
    """Generate a predictable session token (insecure)."""
    # VULNERABILITY: Predictable token generation
    token = f"{user_id}-session-{user_id * 1000}"
    return base64.b64encode(token.encode()).decode()
