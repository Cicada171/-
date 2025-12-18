import base64
import struct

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

    def encode_for_stream_cipher(self, block: bytes, key: bytes):
        S = self.expand_key(key)

        A = struct.unpack("<I", block[:4])[0]
        B = struct.unpack("<I", block[4:])[0]

        A = (A + S[0]) & 0xFFFFFFFF
        B = (B + S[1]) & 0xFFFFFFFF

        for i in range(1, self.r + 1):
            A = (self.left_shift(A ^ B, B) + S[2 * i]) & 0xFFFFFFFF
            B = (self.left_shift(B ^ A, A) + S[2 * i + 1]) & 0xFFFFFFFF

        return struct.pack("<II", A, B)


class StreamCipherWithRC5:
    def generate_keystream(self, rc5, length, key):
        stream = bytearray(length)
        counter = 0
        pos = 0

        while pos < length:
            ctr_block = struct.pack("<Q", counter)
            gamma = rc5.encode_for_stream_cipher(ctr_block, key)

            take = min(8, length - pos)
            stream[pos:pos + take] = gamma[:take]

            pos += take
            counter += 1

        return bytes(stream)

    def encode(self, text, key):
        rc5 = RC5()
        pt = text.encode("utf-8")
        gamma = self.generate_keystream(rc5, len(pt), key)
        ct = bytes(pt[i] ^ gamma[i] for i in range(len(pt)))
        return base64.b64encode(ct).decode()

    def decode(self, text, key):
        rc5 = RC5()
        ct = base64.b64decode(text)
        gamma = self.generate_keystream(rc5, len(ct), key)
        pt = bytes(ct[i] ^ gamma[i] for i in range(len(ct)))
        return pt.decode("utf-8")


def main():
    cipher = StreamCipherWithRC5()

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
            key = input("Введите ключ (16 байт): ").encode("utf-8")

            if len(key) != 16:
                print(" Ключ должен быть ровно 16 байт")
                continue

            encrypted = cipher.encode(text, key)
            print("Зашифрованный текст:")
            print(encrypted)

        elif choice == "2":
            text = input("Введите зашифрованный текст: ")
            key = input("Введите ключ (16 байт): ").encode("utf-8")

            if len(key) != 16:
                print(" Ключ должен быть ровно 16 байт")
                continue

            try:
                decrypted = cipher.decode(text, key)
                print("Расшифрованный текст:")
                print(decrypted)
            except Exception as e:
                print("Ошибка расшифровки:", e)

        else:
            print(" Неверный выбор")


if __name__ == "__main__":
    main()
