import math

class GermanCipher:
    def __init__(self):
        self.sequence = "adfgvx"
        self.all_symbols = "abcdefghijklmnopqrstuvwxyz1234567890"

        self.replacement_table = []
        for i in range(len(self.sequence)):
            start = len(self.sequence) * i
            arr = list(self.all_symbols[start:start + len(self.sequence)])
            self.replacement_table.append(arr)

        self.replacement = {}
        self.reverse_replacement = {}
        for i in range(len(self.replacement_table)):
            for j in range(len(self.replacement_table[0])):
                self.replacement[self.replacement_table[i][j]] = self.sequence[i] + self.sequence[j]
                self.reverse_replacement[self.sequence[i] + self.sequence[j]] = self.replacement_table[i][j]

    def encode(self, text, key):
        text = text.lower()
        encoded_sequence = ""
        for ch in text:
            if ch in self.replacement:
                encoded_sequence += self.replacement[ch]

        new_table = [list(key)]
        rows_count = math.ceil(len(encoded_sequence) / len(key))
        for i in range(rows_count):
            arr = list(encoded_sequence[i * len(key):(i + 1) * len(key)])
            new_table.append(arr)

        new_table = self.sort_columns(new_table)

        encoded_text = ""
        for j in range(len(new_table[0])):
            for i in range(1, len(new_table)):
                if j < len(new_table[i]):
                    encoded_text += new_table[i][j]

        return encoded_text

    def decode(self, text, key):
        text = text.replace(" ", "").lower()
        if len(text) % 2 != 0:
            return "Некорректный формат зашифрованного текста"

        header = list(key)
        full_rows = len(text) // len(key)
        remainder = len(text) % len(key)

        columns = []
        for i, letter in enumerate(header):
            length = full_rows + 1 if i < remainder else full_rows
            columns.append({"letter": letter, "index": i, "length": length, "data": []})

        sorted_columns = sorted(columns, key=lambda x: (x["letter"], x["index"]))

        start = 0
        for col in sorted_columns:
            col["data"] = list(text[start:start + col["length"]])
            start += col["length"]

        restored_table = [None] * len(key)
        for col in sorted_columns:
            restored_table[col["index"]] = col["data"]

        rows_count = full_rows + (1 if remainder > 0 else 0)
        encoded_sequence = ""
        for i in range(rows_count):
            for col in range(len(key)):
                if i < len(restored_table[col]):
                    encoded_sequence += restored_table[col][i]

        decoded_text = ""
        for i in range(0, len(encoded_sequence), 2):
            pair = encoded_sequence[i:i + 2]
            if pair in self.reverse_replacement:
                decoded_text += self.reverse_replacement[pair]

        return decoded_text

    @staticmethod
    def sort_columns(matrix):
        max_len = len(matrix[0])
        for row in matrix:
            while len(row) < max_len:
                row.append('')

        column_data = []
        for j in range(len(matrix[0])):
            column = [matrix[i][j] for i in range(len(matrix))]
            column_data.append({"index": j, "first_row_value": matrix[0][j], "data": column})

        column_data.sort(key=lambda x: (x["first_row_value"], x["index"]))

        new_matrix = []
        for i in range(len(matrix)):
            new_matrix.append([column_data[j]["data"][i] for j in range(len(column_data))])

        return new_matrix



cipher = GermanCipher()

text = input("Введите текст: ").strip()
key = input("Введите ключ(secret): ").strip()

encoded_text = cipher.encode(text, key)
print("\nЗашифрованный текст:", encoded_text)

while True:
    print("\nВыберите действие:")
    print("1 — зашифровать новый текст")
    print("2 — расшифровать текущий текст")
    print("0 — выход")

    choice = input("Ваш выбор: ").strip()

    if choice == "0":
        print("Выход из программы.")
        break

    elif choice == "1":
        text = input("Введите текст: ").strip()
        key = input("Введите ключ: ").strip()
        encoded_text = cipher.encode(text, key)
        print("Зашифрованный текст:", encoded_text)

    elif choice == "2":
        decoded_text = cipher.decode(encoded_text, key)
        print("Расшифрованный текст:", decoded_text)

    else:
        print("Неверный выбор, попробуйте снова.")
