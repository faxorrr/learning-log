import sys


def find_ips(path):
    counts_ips = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if parts[8] == "401":
                ip = parts[0]
                if ip in counts_ips:
                    counts_ips[ip] += 1
                else:
                    counts_ips[ip] = 1
                 
    return counts_ips

    


def main():
    if len(sys.argv) < 2:
        print("Использование: python3 top_ips.py <файл>")
        return

    path = sys.argv[1]

    try:
        counts_ips = find_ips(path)
    except FileNotFoundError:
        print("Файл не найден. Проверьте путь к файлу и попробуйте снова.")
        return

    for ip in counts_ips:
        print(f"Обратить внимание: IP-адрес {ip} встречается: {counts_ips[ip]} раз(а) с кодом 401")
    print(f"Найденные IP-адреса с кодом 401: {len(counts_ips)}")

main()

