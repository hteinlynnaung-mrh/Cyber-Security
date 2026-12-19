# Experiment 1: Hash Generation

import hashlib

messages = [
    "Hello World",
    "Cryptography",
    "Python Programming",
    "Hello World"
]

print("EXPERIMENT 1: HASH GENERATION")
print("-" * 70)

for message in messages:
    # Generate SHA-256 hash
    hash_value = hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

    print("Message   :", message)
    print("SHA-256   :", hash_value)
    print("Length    :", len(hash_value) * 4, "bits")
    print("-" * 70)
