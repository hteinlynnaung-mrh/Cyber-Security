import os
import time
import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# EXPERIMENT SETTINGS
# ==========================================
plaintext = (
    "Data Encryption protects information "
    "during network transmission."
).encode("utf-8")

REPEAT = 100

print("=" * 65)
print("DATA ENCRYPTION: SYMMETRIC AND ASYMMETRIC")
print("=" * 65)

print("\nOriginal Plaintext:")
print(plaintext.decode("utf-8"))

# CASE 1: SYMMETRIC ENCRYPTION (AES-256-GCM)
# ==========================================
print("\n" + "=" * 65)
print("CASE 1: SYMMETRIC ENCRYPTION (AES-256-GCM)")
print("=" * 65)

# Generate one secret key (256 bits)
aes_key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(aes_key)

# Generate a unique 96-bit nonce
nonce = os.urandom(12)

# Encryption
start = time.perf_counter()

ciphertext_aes = aes.encrypt(
    nonce,
    plaintext,
    None
)

aes_encrypt_time = time.perf_counter() - start

# Decryption
start = time.perf_counter()

decrypted_aes = aes.decrypt(
    nonce,
    ciphertext_aes,
    None
)

aes_decrypt_time = time.perf_counter() - start

print("\nAES Key (Base64):")
print(base64.b64encode(aes_key).decode())

print("\nCiphertext (Base64):")
print(base64.b64encode(ciphertext_aes).decode())

print("\nDecrypted Plaintext:")
print(decrypted_aes.decode("utf-8"))

print("\nAES Encryption Time:")
print(f"{aes_encrypt_time * 1000:.6f} ms")

print("AES Decryption Time:")
print(f"{aes_decrypt_time * 1000:.6f} ms")

print("AES Verification:")
print("SUCCESS" if decrypted_aes == plaintext else "FAILED")

# CASE 2: ASYMMETRIC ENCRYPTION (RSA-2048)
# ==========================================
print("\n" + "=" * 65)
print("CASE 2: ASYMMETRIC ENCRYPTION (RSA-2048)")
print("=" * 65)

# Generate RSA private and public keys
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

# RSA-OAEP with SHA-256
rsa_padding = padding.OAEP(
    mgf=padding.MGF1(
        algorithm=hashes.SHA256()
    ),
    algorithm=hashes.SHA256(),
    label=None
)

# Encryption using Public Key
start = time.perf_counter()

ciphertext_rsa = public_key.encrypt(
    plaintext,
    rsa_padding
)

rsa_encrypt_time = time.perf_counter() - start

# Decryption using Private Key
start = time.perf_counter()

decrypted_rsa = private_key.decrypt(
    ciphertext_rsa,
    rsa_padding
)

rsa_decrypt_time = time.perf_counter() - start

print("\nRSA Public Key:")
print(public_key.public_numbers().n)

print("\nCiphertext (Base64):")
print(base64.b64encode(ciphertext_rsa).decode())

print("\nDecrypted Plaintext:")
print(decrypted_rsa.decode("utf-8"))

print("\nRSA Encryption Time:")
print(f"{rsa_encrypt_time * 1000:.6f} ms")

print("RSA Decryption Time:")
print(f"{rsa_decrypt_time * 1000:.6f} ms")

print("RSA Verification:")
print("SUCCESS" if decrypted_rsa == plaintext else "FAILED")

# CASE 3: PERFORMANCE COMPARISON
# ==========================================
print("\n" + "=" * 65)
print("CASE 3: PERFORMANCE COMPARISON")
print("=" * 65)

# Repeat encryption/decryption to reduce
# the influence of a single timing measurement.

aes_enc_total = 0
aes_dec_total = 0
rsa_enc_total = 0
rsa_dec_total = 0

for _ in range(REPEAT):

    # AES encryption and decryption
    test_nonce = os.urandom(12)

    start = time.perf_counter()
    test_cipher_aes = aes.encrypt(
        test_nonce, plaintext, None
    )
    aes_enc_total += time.perf_counter() - start

    start = time.perf_counter()
    test_plain_aes = aes.decrypt(
        test_nonce, test_cipher_aes, None
    )
    aes_dec_total += time.perf_counter() - start

    # RSA encryption and decryption
    start = time.perf_counter()
    test_cipher_rsa = public_key.encrypt(
        plaintext, rsa_padding
    )
    rsa_enc_total += time.perf_counter() - start

    start = time.perf_counter()
    test_plain_rsa = private_key.decrypt(
        test_cipher_rsa, rsa_padding
    )
    rsa_dec_total += time.perf_counter() - start

# Calculate average processing time
aes_enc_avg = (aes_enc_total / REPEAT) * 1000
aes_dec_avg = (aes_dec_total / REPEAT) * 1000

rsa_enc_avg = (rsa_enc_total / REPEAT) * 1000
rsa_dec_avg = (rsa_dec_total / REPEAT) * 1000

print(f"\nNumber of repetitions: {REPEAT}")

print("\nAverage Processing Time:")
print("-" * 45)

print(f"AES Encryption: {aes_enc_avg:.6f} ms")
print(f"AES Decryption: {aes_dec_avg:.6f} ms")

print(f"RSA Encryption: {rsa_enc_avg:.6f} ms")
print(f"RSA Decryption: {rsa_dec_avg:.6f} ms")

print("\nCiphertext Size:")
print(f"AES: {len(ciphertext_aes)} bytes")
print(f"RSA: {len(ciphertext_rsa)} bytes")

print("\nFinal Verification:")
print("AES:", "PASS" if test_plain_aes == plaintext else "FAIL")
print("RSA:", "PASS" if test_plain_rsa == plaintext else "FAIL")

print("\nExperiment Completed.")
