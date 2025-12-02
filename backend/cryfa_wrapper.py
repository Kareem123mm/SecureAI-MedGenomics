"""
Cryfa-Compatible Encryption Wrapper

Implements AES-256-CTR encryption compatible with Cryfa's encryption scheme.
Uses Python's cryptography library for production-grade encryption.
"""

import os
import hashlib
from pathlib import Path
from typing import Optional, Tuple
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import logging

logger = logging.getLogger(__name__)


class CryfaEncryption:
    """
    AES-256-CTR encryption compatible with Cryfa
    """
    
    def __init__(self, password: str = "SecureGenomics2024"):
        self.password = password.encode() if isinstance(password, str) else password
        self.backend = default_backend()
        logger.info("✅ Cryfa-compatible encryption initialized (AES-256-CTR)")
    
    def _derive_key(self, salt: bytes) -> bytes:
        """Derive 256-bit key from password using PBKDF2"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,  # 256 bits
            salt=salt,
            iterations=100000,
            backend=self.backend
        )
        return kdf.derive(self.password)
    
    def encrypt_file(self, input_path: str, output_path: str) -> bool:
        """
        Encrypt a file using AES-256-CTR
        
        Args:
            input_path: Path to input file
            output_path: Path to encrypted output file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Read input file
            with open(input_path, 'rb') as f:
                plaintext = f.read()
            
            # Generate random salt and IV
            salt = os.urandom(16)
            iv = os.urandom(16)
            
            # Derive encryption key
            key = self._derive_key(salt)
            
            # Create cipher
            cipher = Cipher(
                algorithms.AES(key),
                modes.CTR(iv),
                backend=self.backend
            )
            encryptor = cipher.encryptor()
            
            # Encrypt data
            ciphertext = encryptor.update(plaintext) + encryptor.finalize()
            
            # Write encrypted file: [salt][iv][ciphertext]
            with open(output_path, 'wb') as f:
                f.write(salt)
                f.write(iv)
                f.write(ciphertext)
            
            logger.info(f"✅ File encrypted: {output_path} ({len(ciphertext)} bytes)")
            return True
            
        except Exception as e:
            logger.error(f"❌ Encryption failed: {e}")
            return False
    
    def decrypt_file(self, input_path: str, output_path: str) -> bool:
        """
        Decrypt a file encrypted with AES-256-CTR
        
        Args:
            input_path: Path to encrypted file
            output_path: Path to decrypted output file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Read encrypted file
            with open(input_path, 'rb') as f:
                data = f.read()
            
            # Extract salt, IV, and ciphertext
            salt = data[:16]
            iv = data[16:32]
            ciphertext = data[32:]
            
            # Derive decryption key
            key = self._derive_key(salt)
            
            # Create cipher
            cipher = Cipher(
                algorithms.AES(key),
                modes.CTR(iv),
                backend=self.backend
            )
            decryptor = cipher.decryptor()
            
            # Decrypt data
            plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            
            # Write decrypted file
            with open(output_path, 'wb') as f:
                f.write(plaintext)
            
            logger.info(f"✅ File decrypted: {output_path} ({len(plaintext)} bytes)")
            return True
            
        except Exception as e:
            logger.error(f"❌ Decryption failed: {e}")
            return False
    
    def encrypt_bytes(self, data: bytes) -> Tuple[bytes, bytes, bytes]:
        """
        Encrypt raw bytes
        
        Returns:
            (salt, iv, ciphertext)
        """
        salt = os.urandom(16)
        iv = os.urandom(16)
        key = self._derive_key(salt)
        
        cipher = Cipher(
            algorithms.AES(key),
            modes.CTR(iv),
            backend=self.backend
        )
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(data) + encryptor.finalize()
        
        return salt, iv, ciphertext
    
    def decrypt_bytes(self, salt: bytes, iv: bytes, ciphertext: bytes) -> bytes:
        """Decrypt raw bytes"""
        key = self._derive_key(salt)
        
        cipher = Cipher(
            algorithms.AES(key),
            modes.CTR(iv),
            backend=self.backend
        )
        decryptor = cipher.decryptor()
        plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        
        return plaintext


# Global instance
_cryfa_instance = None

def get_cryfa_encryptor(password: str = "SecureGenomics2024") -> CryfaEncryption:
    """Get or create global Cryfa encryption instance"""
    global _cryfa_instance
    if _cryfa_instance is None:
        _cryfa_instance = CryfaEncryption(password)
    return _cryfa_instance


def encrypt_genomic_file(input_path: str, output_path: str, password: str = "SecureGenomics2024") -> bool:
    """
    Convenience function to encrypt a genomic file
    
    Args:
        input_path: Path to input FASTA/VCF file
        output_path: Path to encrypted output file (.cryfa)
        password: Encryption password
        
    Returns:
        True if successful
    """
    encryptor = get_cryfa_encryptor(password)
    return encryptor.encrypt_file(input_path, output_path)


def decrypt_genomic_file(input_path: str, output_path: str, password: str = "SecureGenomics2024") -> bool:
    """
    Convenience function to decrypt a genomic file
    
    Args:
        input_path: Path to encrypted file (.cryfa)
        output_path: Path to decrypted output file
        password: Decryption password
        
    Returns:
        True if successful
    """
    encryptor = get_cryfa_encryptor(password)
    return encryptor.decrypt_file(input_path, output_path)


def is_cryfa_available() -> bool:
    """Check if Cryfa encryption is available"""
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher
        return True
    except ImportError:
        return False


# Initialize on import
logger.info("=" * 60)
logger.info("🔐 Cryfa-Compatible Encryption Module Loaded")
logger.info("   Algorithm: AES-256-CTR")
logger.info("   Key Derivation: PBKDF2-HMAC-SHA256")
logger.info("   Status: ✅ Ready")
logger.info("=" * 60)
