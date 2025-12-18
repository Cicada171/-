def mod_pow(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp >>= 1
        base = (base * base) % mod
    return result


def mod_inverse(a, m):
    old_r, r = a, m
    old_s, s = 1, 0

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s

    if old_s < 0:
        old_s += m
    return old_s


class ElGamal:
    def __init__(self):
        self.p = 257
        self.g = 3
        self.public_key = None
        self.private_key = None

    def generate_keys(self):
        self.private_key = 102
        y = mod_pow(self.g, self.private_key, self.p)
        self.public_key = {"y": y, "g": self.g, "p": self.p}

    def encode(self, m):
        y = self.public_key["y"]
        k = 178

        a = mod_pow(self.g, k, self.p)
        b = (mod_pow(y, k, self.p) * m) % self.p

        return a, b

    def decode(self, a, b):
        a_x = mod_pow(a, self.private_key, self.p)
        inv = mod_inverse(a_x, self.p)
        return (b * inv) % self.p

    def encode_text(self, text):
        result = []
        for byte in text.encode("utf-8"):
            a, b = self.encode(byte)
            result.append(f"{a}:{b}")
        return ";".join(result)

    def decode_text(self, text):
        bytes_out = []
        for pair in text.split(";"):
            if not pair:
                continue
            a, b = map(int, pair.split(":"))
            m = self.decode(a, b)
            bytes_out.append(m)
        return bytes(bytes_out).decode("utf-8")



def main():
    elgamal = ElGamal()
    elgamal.generate_keys()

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

            encrypted = elgamal.encode_text(text)

            print("\n Использованные ключи:")
            print(f"Открытый ключ (y, g, p): "
                  f"({elgamal.public_key['y']}, "
                  f"{elgamal.public_key['g']}, "
                  f"{elgamal.public_key['p']})")
            print(f"Закрытый ключ x: {elgamal.private_key}")

            print("\n Зашифрованный текст:")
            print(encrypted)

        elif choice == "2":
            text = input("Введите зашифрованный текст: ")
            try:
                decrypted = elgamal.decode_text(text)
                print("\n Расшифрованный текст:")
                print(decrypted)
            except Exception as e:
                print("Ошибка:", e)

        else:
            print(" Неверный выбор")


if __name__ == "__main__":
    main()
