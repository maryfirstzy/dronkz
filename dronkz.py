import hashlib

# The reconstructed unsigned transaction data + SIGHASH_ALL
unsigned_tx = bytes.fromhex("01000000013bba13554e223b2c1594954c25f778f30ef9ff3514a1a5b8b9d07374ff8c3c13000000001976a914729f2701db393b39ccf6ec4a390a3c26abecb07b88acffffffff0140420f00000000001976a9140fb0aa8346e4ecf3590500e28d9c240974efbb5b88ac0000000001000000")

# Perform Double SHA-256
first_hash = hashlib.sha256(unsigned_tx).digest()
z_value = hashlib.sha256(first_hash).hexdigest()

print(f"Computed z value: {z_value}")
