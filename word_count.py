import sys
def count_words(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return len(text.split())

def main():
    path = sys.argv[1]
    total = count_words(path)
    print(f"Слов в файле {path}: {total}")


main()



    
        