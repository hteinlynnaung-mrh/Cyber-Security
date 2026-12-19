# Experiment 2: Input Sensitivity

import hashlib

original = "Hello World"

test_messages = [
    "hello World",
    "Hello world",
    "Hello World!",
    "Hello World "
]

def calculate_hash(message):
    return hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

original_hash = calculate_hash(original)

print("EXPERIMENT 2: INPUT SENSITIVITY")
print("=" * 80)

print("Original Message:", repr(original))
print("Original Hash   :", original_hash)
print("-" * 80)

for message in test_messages:

    new_hash = calculate_hash(message)

    print("Modified Message:", repr(message))
    print("New Hash        :", new_hash)

    if new_hash == original_hash:
        print("Result          : SAME HASH")
    else:
        print("Result          : DIFFERENT HASH")

    print("-" * 80)
