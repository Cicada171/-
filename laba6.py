class RC5:
    def __init__(self):
        self.r = 12
        self.w = 32
        self.b = 16
        self.u = self.w // 8
        self.t = 2 * (self.r + 1)
        self.P32 = 0xB7E15163
        self.Q32 = 0x9E3779B9

    def left_shift(self, x, y):
        y %= 32
        return ((x << y) | (x >> (32 - y))) & 0xFFFFFFFF

    def expand_key(self, key: bytes):
        L = [0] * (self.b // self.u)
        for i in range(self.b):
            L[i // self.u] |= key[i] << (8 * (i % self.u))

        S = [0] * self.t
        S[0] = self.P32
        for i in range(1, self.t):
            S[i] = (S[i - 1] + self.Q32) & 0xFFFFFFFF

        i = j = 0
        A = B = 0
        v = 3 * max(self.t, len(L))

        for _ in range(v):
            A = S[i] = self.left_shift((S[i] + A + B) & 0xFFFFFFFF, 3)
            B = L[j] = self.left_shift((L[j] + A + B) & 0xFFFFFFFF, (A + B))
            i = (i + 1) % self.t
            j = (j + 1) % len(L)

        return S

    def encode_for_hash(self, block: bytes, key: bytes):
        S = self.expand_key(key)
        A = int.from_bytes(block[:4], "little")
        B = int.from_bytes(block[4:], "little")

        A = (A + S[0]) & 0xFFFFFFFF
        B = (B + S[1]) & 0xFFFFFFFF

        for i in range(1, self.r + 1):
            A = (self.left_shift(A ^ B, B) + S[2 * i]) & 0xFFFFFFFF
            B = (self.left_shift(B ^ A, A) + S[2 * i + 1]) & 0xFFFFFFFF

        encoded = A.to_bytes(4, "little") + B.to_bytes(4, "little")
        return encoded[:8]  # только 8 байт



def hash_rc5(text: str) -> str:
    data = text.encode("utf-8")
    pad_len = 8 - (len(data) % 8)
    padded = data + bytes(pad_len)

    H = bytes(8)
    rc5 = RC5()

    for i in range(0, len(padded), 8):
        block = padded[i:i + 8]
        key = H + H  # 16 байт
        encoded = rc5.encode_for_hash(block, key)
        H = bytes(encoded[j] ^ block[j] for j in range(8))

    return ''.join(f'{b:02x}' for b in H)



def main():
    print("=== RC5 Hash CLI ===")
    print("Введите текст для получения хэша или пустую строку для выхода.")

    while True:
        text = input("\nВведите текст: ")
        if text == "":
            print("Выход.")
            break
        digest = hash_rc5(text)
        print(f"Хэш (64-бита, hex): {digest}")


if __name__ == "__main__":
    main()
