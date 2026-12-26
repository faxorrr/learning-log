import sys


def find_ips(path):
    ips = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if parts[8] == "401":
                ip = parts[0]
                if ip not in ips:
                    ips.append(ip)
    return ips
    


def main():
    if len(sys.argv) < 2:
        print("Использование: python3 who_401.py <файл>")
        return

    path = sys.argv[1]

    try:
        ips = find_ips(path)
    except FileNotFoundError:
        print("Файл не найден. Проверьте путь к файлу и попробуйте снова.")
        return

    for ip in ips:
        print(f"Обратить внимание: {ip}")
    print(f"Найденные IP-адреса с кодом 401: {len(ips)}")

main()

