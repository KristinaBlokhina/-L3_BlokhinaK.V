import re

# 1. Кількість цифр у рядку
def count_digits(s):
    return sum(1 for ch in s if ch.isdigit())

def task1():
    s = input("Введіть рядок: ")
    print(f"Кількість цифр: {count_digits(s)}")

# 2. Кількість входжень підрядка без count()
def count_substring(s, sub):
    if not sub:
        return 0
    count = 0
    for i in range(len(s) - len(sub) + 1):
        if s[i:i+len(sub)] == sub:
            count += 1
    return count

def task2():
    s = input("Введіть рядок: ")
    sub = input("Введіть підрядок: ")
    print(f"Кількість входжень: {count_substring(s, sub)}")

# 3. Список унікальних слів, розділених пропусками
def unique_words(sentence):
    words = sentence.split()
    return list(dict.fromkeys(words))

def task3():
    sentence = input("Введіть речення: ")
    print("Список унікальних слів:", unique_words(sentence))

# 4. Перевірка на паліндром
def is_palindrome(word):
    word = word.lower()
    for i in range(len(word) // 2):
        if word[i] != word[-i-1]:
            return False
    return True

def task4():
    word = input("Введіть слово: ")
    print("Паліндром" if is_palindrome(word) else "Не паліндром")

# 5. Символи множини, які зустрічаються найчастіше
def most_frequent_from_set(s, chars_set):
    freq = {ch: s.count(ch) for ch in chars_set}
    if not freq or max(freq.values()) == 0:
        return set()
    max_freq = max(freq.values())
    return {ch for ch, cnt in freq.items() if cnt == max_freq}

def task5():
    s = input("Введіть рядок: ")
    chars = input("Введіть символи множини (без пробілів): ")
    chars_set = set(chars)
    result = most_frequent_from_set(s, chars_set)
    print("Символи, що зустрічаються найчастіше:", result)

# 6. Виведення n літер P з номерами (розмір 6x6)
def draw_letter_P_with_number(num):
    lines = []
    for i in range(6):
        if i == 0:
            lines.append("P P P P")
        elif i == 1:
            lines.append("P     P")
        elif i == 2:
            lines.append("P     P")
        elif i == 3:
            lines.append("P P P P")
        elif i == 4:
            lines.append("P")
        elif i == 5:
            lines.append("P")
    # Вставити номер у верхню частину (замість центру верхнього рядка)
    lines[0] = f"P {num} P P"
    return lines

def task6():
    n = int(input("Введіть n (1-9): "))
    for i in range(1, n+1):
        letter = draw_letter_P_with_number(i)
        for line in letter:
            print(line)
        if i != n:
            print()  # порожній рядок між літерами

# 7. Перевірка на ідентифікатор
def is_identifier(word):
    if not word:
        return False
    if not (word[0].isalpha() or word[0] == '_'):
        return False
    for ch in word:
        if not (ch.isalnum() or ch == '_'):
            return False
    return True

def task7():
    word = input("Введіть слово: ")
    print("Це ідентифікатор" if is_identifier(word) else "Не ідентифікатор")

# 8. Координати скарбу
def find_treasure():
    x, y = 0, 0
    while True:
        line = input().strip()
        if line == "Treasure!":
            break
        parts = line.split()
        if len(parts) != 2:
            continue
        direction, steps = parts[0], int(parts[1])
        if direction == "North":
            y += steps
        elif direction == "South":
            y -= steps
        elif direction == "East":
            x += steps
        elif direction == "West":
            x -= steps
    print(x, y)

def task8():
    print("Введіть маршрут (завершіть Treasure!):")
    find_treasure()

# 9. Маскування 16 цифр, залишити останні 4
def mask_card_number(s):
    if len(s) != 16 or not s.isdigit():
        return "Некоректний ввід"
    return f"**** **** **** {s[-4:]}"

def task9():
    s = input("Введіть 16 цифр: ")
    print(mask_card_number(s))

# 10. Перевернути кожне слово, порядок слів незмінний
def reverse_words(sentence):
    return ' '.join(word[::-1] for word in sentence.split())

def task10():
    sentence = input("Введіть речення: ")
    print("Результат:", reverse_words(sentence))

# 11. Відсоток голосних і приголосних
def vowel_consonant_percent(text):
    vowels = set("aeiouyаеєиіїоуюя")
    consonants = set("bcdfghjklmnpqrstvwxzбвгґджзйклмнпрстфхцчшщ")
    text_lower = text.lower()
    total_letters = sum(1 for ch in text_lower if ch.isalpha())
    if total_letters == 0:
        return 0, 0
    vowel_count = sum(1 for ch in text_lower if ch in vowels)
    consonant_count = sum(1 for ch in text_lower if ch in consonants)
    return (vowel_count / total_letters) * 100, (consonant_count / total_letters) * 100

def task11():
    text = input("Введіть текст: ")
    v_percent, c_percent = vowel_consonant_percent(text)
    print(f"Голосні: {v_percent:.2f}%, Приголосні: {c_percent:.2f}%")

# 12. Заміна заборонених слів на [ЦЕНЗУРА]
def censor_text(text, forbidden_words):
    for word in forbidden_words:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        text = pattern.sub("[ЦЕНЗУРА]", text)
    return text

def task12():
    text = input("Введіть текст: ")
    forbidden = input("Введіть заборонені слова через пробіл: ").split()
    print("Результат:", censor_text(text, forbidden))

# 13. Run-Length Encoding та декодування
def rle_encode(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1] + str(count))
            count = 1
    result.append(s[-1] + str(count))
    return ''.join(result)

def rle_decode(encoded):
    result = []
    i = 0
    while i < len(encoded):
        ch = encoded[i]
        i += 1
        num_str = ""
        while i < len(encoded) and encoded[i].isdigit():
            num_str += encoded[i]
            i += 1
        result.append(ch * int(num_str))
    return ''.join(result)

def task13():
    choice = input("Оберіть (1 - кодувати, 2 - декодувати): ")
    if choice == '1':
        s = input("Введіть рядок: ")
        print("Закодовано:", rle_encode(s))
    elif choice == '2':
        s = input("Введіть закодований рядок: ")
        print("Декодовано:", rle_decode(s))
    else:
        print("Невірний вибір")

# 14. Найбільше та найменше дійсне число в рядку
def find_min_max_numbers(s):
    parts = re.split(r'[ ,:;]+', s.strip())
    numbers = []
    for p in parts:
        try:
            numbers.append(float(p))
        except ValueError:
            continue
    if not numbers:
        return None, None
    return min(numbers), max(numbers)

def task14():
    s = input("Введіть рядок дійсних чисел: ")
    mn, mx = find_min_max_numbers(s)
    if mn is None:
        print("Чисел не знайдено")
    else:
        print(f"Найменше: {mn}, Найбільше: {mx}")

# Головне меню
def main():
    while True:
        print("\n" + "="*50)
        print("Оберіть завдання (1-14) або 0 для виходу:")
        for i in range(1, 15):
            print(f"{i} - Завдання {i}")
        choice = input("Ваш вибір: ")
        if choice == '0':
            break
        elif choice == '1':
            task1()
        elif choice == '2':
            task2()
        elif choice == '3':
            task3()
        elif choice == '4':
            task4()
        elif choice == '5':
            task5()
        elif choice == '6':
            task6()
        elif choice == '7':
            task7()
        elif choice == '8':
            task8()
        elif choice == '9':
            task9()
        elif choice == '10':
            task10()
        elif choice == '11':
            task11()
        elif choice == '12':
            task12()
        elif choice == '13':
            task13()
        elif choice == '14':
            task14()
        else:
            print("Невірний вибір")

if __name__ == "__main__":
    main()
