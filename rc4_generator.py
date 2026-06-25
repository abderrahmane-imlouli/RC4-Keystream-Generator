def rc4(key, n_bytes):
    # Key Scheduling Algorithm (KSA)
    S = list(range(256))
    j = 0
    key = [ord(c) for c in key]

    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    # Pseudo Random Generation Algorithm (PRGA)
    i = 0
    j = 0
    keystream = []

    for _ in range(n_bytes):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]

        K = S[(S[i] + S[j]) % 256]
        keystream.append(K)

    return bytes(keystream)


# key for RC4
key = "mysecretkey"

# generate 1 million bits = 125000 bytes
data = rc4(key, 125000)

# convert to bit string
bits = ''.join(f'{byte:08b}' for byte in data)

# save to file
with open("rc4_1M_bits.txt", "w") as f:
    f.write(bits)

print("Generated 1,000,000-bit RC4 key")
