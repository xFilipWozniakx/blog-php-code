import os
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


NONCE_SIZE = 12
KEY_SIZE = 32
TAG_SIZE = 16
MAGIC = b"AESGCM01"


def load_key(key):
    key_bytes = bytes.fromhex(key)

    if len(key_bytes) != KEY_SIZE:
        raise ValueError("AES-256 requires a 32-byte key.")

    return key_bytes


def encrypt(input_file, output_file, key):
    nonce = os.urandom(NONCE_SIZE)

    aesgcm = AESGCM(key)

    plaintext = input_file.read_bytes()
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)

    output_file.write_bytes(MAGIC + nonce + ciphertext)


def decrypt(input_file, output_file, key):
    encrypted_data = input_file.read_bytes()

    if not encrypted_data.startswith(MAGIC):
        raise ValueError("Invalid encrypted file format.")

    nonce_start = len(MAGIC)
    nonce_end = nonce_start + NONCE_SIZE

    nonce = encrypted_data[nonce_start:nonce_end]
    ciphertext = encrypted_data[nonce_end:]

    if len(ciphertext) < TAG_SIZE:
        raise ValueError("Incomplete encrypted data.")

    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    output_file.write_bytes(plaintext)


def main():

    # Usage: python3 backup-crypt.py <encrypt|decrypt> <input> <output>
    # takes cryptography and python3 to work

    action = sys.argv[1]
    input_file = Path(sys.argv[2])
    output_file = Path(sys.argv[3])
    key = load_key(os.environ["AES_256_BACKUP"])

    if action not in ("encrypt", "decrypt"):
        raise ValueError("Unknown action.")

    if not input_file.is_file():
        raise FileNotFoundError(input_file)

    if output_file.exists():
        raise FileExistsError(output_file)

    if action == "encrypt":
        encrypt(input_file, output_file, key)
    else:
        decrypt(input_file, output_file, key)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
