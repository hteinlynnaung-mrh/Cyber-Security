from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"Confidential Information"

encrypted = cipher.encrypt(message)

decrypted = cipher.decrypt(encrypted)

print("Plain Text: ", message)
print("Encrypted: ", encrypted)
print("Decrypted: ", decrypted)


