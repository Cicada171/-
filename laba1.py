class SingleAlphabetReplacementCipher:
    def __init__(self, language="en"):
        if language == "en":
            self.frequency = {
                "e": 12.7, "t": 9.06, "a": 8.17, "o": 7.51, "i": 6.97, 
                "n": 6.75, "s": 6.33, "h": 6.09, "r": 5.99, "d": 4.25,
                "l": 4.03, "c": 2.78, "u": 2.76, "m": 2.41, "w": 2.36,
                "f": 2.23, "g": 2.02, "y": 1.97, "p": 1.93, "b": 1.49, 
                "v": 0.98, "k": 0.77, "x": 0.15, "j": 0.15, "q": 0.1, "z": 0.05
            }
        else:  
            self.frequency = {
                "о": 10.97, "е": 8.45, "а": 8.01, "и": 7.35,
                "н": 6.7, "т": 6.26, "с": 5.47, "р": 4.73,
                "в": 4.54, "л": 4.4, "к": 3.49, "м": 3.21,
                "д": 2.98, "п": 2.81, "у": 2.62, "я": 2.01,
                "ы": 1.9, "ь": 1.74, "г": 1.7, "з": 1.65,
                "б": 1.59, "ч": 1.44, "й": 1.21, "х": 0.97,
                "ж": 0.94, "ш": 0.73, "ю": 0.64, "ц": 0.48,
                "щ": 0.36, "э": 0.32, "ф": 0.26, "ъ": 0.04, "ё": 0.04
            }

    def encode(self, text, key):
        text = text.lower()
        return "".join(key.get(c, c) for c in text)

    def decode(self, text, key):
        text = text.lower()
        reversed_key = {v: k for k, v in key.items()}
        return "".join(reversed_key.get(c, c) for c in text)

    def break_cipher(self, text):
        text = text.lower()
        symbol_count = {}
        total_symbols = 0

        for c in text:
            if c in self.frequency:
                symbol_count[c] = symbol_count.get(c, 0) + 1
                total_symbols += 1

        if total_symbols == 0:
            return text  

        
        for c in symbol_count:
            symbol_count[c] = (symbol_count[c] / total_symbols) * 100

        sorted_text_letters = sorted(symbol_count, key=lambda x: symbol_count[x], reverse=True)
        sorted_freq_letters = sorted(self.frequency, key=lambda x: self.frequency[x], reverse=True)

        key = {}
        for i in range(min(len(sorted_text_letters), len(sorted_freq_letters))):
            key[sorted_freq_letters[i]] = sorted_text_letters[i]

        return self.decode(text, key)


def parse_key_input(key_input):
    key = {}
    if key_input.strip():
        pairs = key_input.split()
        for pair in pairs:
            if "=" in pair:
                k, v = pair.split("=")
                key[k.strip().lower()] = v.strip().lower()
    return key


if __name__ == "__main__":
    
    lang = input("Выберите язык (en/ru): ").strip().lower()
    cipher = SingleAlphabetReplacementCipher(language=lang)

   
    text = input("Введите текст: ")

    #
    print("Введите ключ в формате 'а=о б=в':")
    key_input = input().strip()
    key = parse_key_input(key_input)

    while True:
        print("\nВыберите действие:")
        print("1 - Шифровать текст")
        print("2 - Дешифровать текст")
        print("3 - Попытаться взломать текст ")
        print("0 - Выйти")
        action = input("Ваш выбор: ").strip()

        if action == "0":
            print("Выход из программы.")
            break

        if action == "1":
            if not key:
                print("Ключ не задан! Сначала введите ключ.")
            else:
                print("Закодированный текст:", cipher.encode(text, key))
        elif action == "2":
            if not key:
                print("Ключ не задан! Сначала введите ключ.")
            else:
                print("Декодированный текст:", cipher.decode(text, key))
        elif action == "3":
            print("Попытка взлома текста:")
            print("Результат:", cipher.break_cipher(text))
        else:
            print("Неверный выбор, попробуйте снова.")
