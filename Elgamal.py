

def power(base, exp, mod):
    """Fast modular exponentiation"""
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2:
            result = (result * base) % mod
        exp //= 2
        base = (base * base) % mod
    return result

def mod_inverse(a, p):
    """Find modular inverse of a under modulo p"""
    for i in range(1, p):
        if (a * i) % p == 1:
            return i
    return None

print("========== ElGamal Cryptosystem ==========")

# Step 1: Key Generation
p = int(input("Enter a large prime number p: "))
g = int(input("Enter a primitive root g: "))
x = int(input("Enter private key x (1 < x < p-1): "))

y = power(g, x, p)   # public key component

print("\n🔑 KEY GENERATION")
print(f"Public Key  : (p={p}, g={g}, y={y})")
print(f"Private Key : x={x}")

# Step 2: Encryption
M = int(input("\nEnter message (M < p): "))
k = int(input("Enter random integer k (1 < k < p-1): "))

C1 = power(g, k, p)
C2 = (M * power(y, k, p)) % p

print("\n🧩 ENCRYPTION")
print(f"Ciphertext: (C1={C1}, C2={C2})")

# Step 3: Decryption
s = power(C1, x, p)
s_inv = mod_inverse(s, p)
M_decrypted = (C2 * s_inv) % p

print("\n🔓 DECRYPTION")
print(f"Computed s  = {s}")
print(f"s inverse   = {s_inv}")
print(f"Decrypted Message: {M_decrypted}")

# Verification
if M == M_decrypted:
    print("\n✅ SUCCESS: Original message recovered correctly!")
else:
    print("\n❌ ERROR: Decryption failed. Check your inputs.")
