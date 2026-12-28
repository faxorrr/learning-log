import sys

def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return len(f.readlines())

def count_matches(path, text):
    count = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if text in line:
                count = count + 1
    return count

def main():
    if len(sys.argv) < 2:
        print("Использование: python3 safe_count.py <файл>")
        return
    path = sys.argv[1]
    try:
        print(f"Строк: {count_lines(path)}")
        print(f"404: {count_matches(path, ' 404 ')}")
        print(f"401: {count_matches(path, ' 401 ')}")
    except FileNotFoundError:
        print("Файл не найден. Проверьте путь к файлу и попробуйте снова.")

main()