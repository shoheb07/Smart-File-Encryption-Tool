from cryptography.fernet import Fernet
import base64
import hashlib

# Generate key from password
def generate_key(password):
    password_bytes = password.encode()
    key = hashlib.sha256(password_bytes).digest()
    return base64.urlsafe_b64encode(key)

# Encrypt file
def encrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted = fernet.encrypt(data)

    with open(file_path + ".enc", "wb") as file:
        file.write(encrypted)

# Decrypt file
def decrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        encrypted = file.read()

    decrypted = fernet.decrypt(encrypted)

    output = file_path.replace(".enc", "")

    with open(output, "wb") as file:
        file.write(decrypted)
