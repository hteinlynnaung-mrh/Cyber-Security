# Experiment 3: Avalanche Effect

import hashlib
import random

def sha256_bytes(data):
    return hashlib.sha256(data).digest()


def hamming_distance(hash1, hash2):
    # Count the number of different bits
    return sum(
        bin(a ^ b).count("1")
        for a, b in zip(hash1, hash2)
    )


def flip_one_bit(data, bit_position):
    modified = bytearray(data)

    byte_index = bit_position // 8
    bit_index = bit_position % 8

    # Flip exactly one bit
    modified[byte_index] ^= (1 << bit_index)

    return bytes(modified)


# Original input
message = "Cryptographic Hash Functions"
original_data = message.encode("utf-8")

original_hash = sha256_bytes(original_data)

# Experiment settings
random.seed(42)
number_of_trials = 100

results = []

print("EXPERIMENT 3: AVALANCHE EFFECT")
print("=" * 75)

for trial in range(number_of_trials):

    # Select one random bit
    bit_position = random.randint(
        0, len(original_data) * 8 - 1
    )

    # Modify exactly one input bit
    modified_data = flip_one_bit(
        original_data,
        bit_position
    )

    modified_hash = sha256_bytes(modified_data)

    # Calculate Hamming Distance
    hd = hamming_distance(
        original_hash,
        modified_hash
    )

    percentage = (hd / 256) * 100

    results.append((trial + 1, bit_position, hd, percentage))

    print(
        f"Trial {trial + 1:3d} | "
        f"Bit Position: {bit_position:3d} | "
        f"Changed Bits: {hd:3d} | "
        f"Change: {percentage:.2f}%"
    )


# Calculate average results
average_hd = sum(r[2] for r in results) / number_of_trials
average_percentage = sum(r[3] for r in results) / number_of_trials

print("\nSUMMARY")
print("-" * 75)
print("Total Trials       :", number_of_trials)
print("Average Hamming Distance:", round(average_hd, 2))
print("Average Changed Bits    :", round(average_percentage, 2), "%")
print("Expected Average        : Approximately 50%")
