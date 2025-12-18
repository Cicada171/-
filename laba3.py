import base64
import struct
import secrets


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

    def right_shift(self, x, y):
        y %= 32
        return ((x >> y) | (x << (32 - y))) & 0xFFFFFFFF

    def expand_key(self, key: bytes):
        L = [0] * ((self.b + self.u - 1) // self.u)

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

    def encode_block(self, A, B, S):
        A = (A + S[0]) & 0xFFFFFFFF
        B = (B + S[1]) & 0xFFFFFFFF

        for i in range(1, self.r + 1):
            A = (self.left_shift(A ^ B, B) + S[2 * i]) & 0xFFFFFFFF
            B = (self.left_shift(B ^ A, A) + S[2 * i + 1]) & 0xFFFFFFFF

        return A, B

    def decode_block(self, A, B, S):
        for i in range(self.r, 0, -1):
            B = self.right_shift((B - S[2 * i + 1]) & 0xFFFFFFFF, A) ^ A
            A = self.right_shift((A - S[2 * i]) & 0xFFFFFFFF, B) ^ B

        B = (B - S[1]) & 0xFFFFFFFF
        A = (A - S[0]) & 0xFFFFFFFF

        return A, B

    def pad(self, data: bytes):
        pad_len = 8 - (len(data) % 8)
        return data + bytes([pad_len] * pad_len)

    def unpad(self, data: bytes):
        pad_len = data[-1]
        if pad_len < 1 or pad_len > 8:
            raise ValueError("Некорректный паддинг")
        if data[-pad_len:] != bytes([pad_len] * pad_len):
            raise ValueError("Некорректный паддинг")
        return data[:-pad_len]

    def encode(self, text: str, key: bytes):
        plaintext = text.encode("utf-8")
        padded = self.pad(plaintext)
        S = self.expand_key(key)

        ciphertext = bytearray()

        for i in range(0, len(padded), 8):
            A, B = struct.unpack("<II", padded[i:i + 8])
            A2, B2 = self.encode_block(A, B, S)
            ciphertext += struct.pack("<II", A2, B2)

        return base64.b64encode(ciphertext).decode()

    def decode(self, ciphertext_b64: str, key: bytes):
        data = base64.b64decode(ciphertext_b64)
        if len(data) % 8 != 0:
            raise ValueError("Некорректная длина шифра")

        S = self.expand_key(key)
        plaintext = bytearray()

        for i in range(0, len(data), 8):
            A, B = struct.unpack("<II", data[i:i + 8])
            A2, B2 = self.decode_block(A, B, S)
            plaintext += struct.pack("<II", A2, B2)

        return self.unpad(plaintext).decode("utf-8")


def main():
    rc5 = RC5()

    print("=== RC5 (32/12/16) ===")

    while True:
        print("\n1 — Зашифровать")
        print("2 — Расшифровать")
        print("0 — Выход")

        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            print("Выход.")
            break

        elif choice == "1":
            text = input("Введите текст: ")
            key_text = input("Введите ключ (любая строка): ")

            key = key_text.encode("utf-8")[:16].ljust(16, b'\x00')

            encrypted = rc5.encode(text, key)
            print("\nЗашифрованный текст (Base64):")
            print(encrypted)

        elif choice == "2":
            ciphertext = input("Введите зашифрованный текст (Base64): ")
            key_text = input("Введите ключ: ")

            key = key_text.encode("utf-8")[:16].ljust(16, b'\x00')

            try:
                decrypted = rc5.decode(ciphertext, key)
                print("\nРасшифрованный текст:")
                print(decrypted)
            except Exception as e:
                print("Ошибка расшифровки:", e)

        else:
            print("Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()
