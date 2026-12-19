# Lab 2: Integrity – SHA-256 Hashing
import hashlib

data1 = "Student Score = 85"
data2 = "Student Score = 95"

hash1 = hashlib.sha256(
    data1.encode()
).hexdigest()

hash2 = hashlib.sha256(
    data2.encode()
).hexdigest()

print("Hash 1:", hash1)
print("Hash 2:", hash2)
print("Integrity:", hash1 == hash2)