import secrets

# Public parameters (shared)
p = 23  # prime
g = 5   # generator

print("Public parameters:")
print(f"  p = {p}")
print(f"  g = {g}")
print()

# Alice's private key (a) and public key (A)
a = secrets.randbelow(p - 2) + 1  # 1 .. p-2
A = pow(g, a, p)

print("Alice's keys:")
print(f"  Private a = {a}")
print(f"  Public  A = {A}")
print()

# Bob's private key (b) and public key (B)
b = secrets.randbelow(p - 2) + 1
B = pow(g, b, p)

print("Bob's keys:")
print(f"  Private b = {b}")
print(f"  Public  B = {B}")
print()

# Shared secrets
shared_alice = pow(B, a, p)  # (B^a mod p)
shared_bob   = pow(A, b, p)  # (A^b mod p)

print("Shared secrets computed by both sides:")
print(f"  Alice's shared secret = {shared_alice}")
print(f"  Bob's   shared secret = {shared_bob}")
print()

if shared_alice == shared_bob:
    print("✅ Shared secrets MATCH – Diffie-Hellman key exchange successful.")
else:
    print("❌ Shared secrets DO NOT match – something is wrong.")