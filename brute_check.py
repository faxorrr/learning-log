import sys


def count_matches(path, ip):
    count = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if " 401 " in line and parts[0] == ip:
                count += 1
    return count


def main():
    if len(sys.argv) < 3:
        print("Использование: python3 brute_check.py <файл> <ip>")
        return

    path = sys.argv[1]
    ip = sys.argv[2]

    try:
        count = count_matches(path, ip)
    except FileNotFoundError:
        print("Файл не найден. Проверьте путь к файлу и попробуйте снова.")
        return

    if count > 10:
        print(f"ALERT: возможный перебор паролей с {ip} ({count} попыток)")
    else:
        print("OK")

main()

