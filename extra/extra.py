import re

def load_text(filename):
    with open(filename, 'r',encoding='utf-8') as file:
        return file.read()
    
def count_words(text):
    words = re.findall(r"[a-z]+", text.lower())
    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts

def display_results(counts):
    sorted_words = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_words:
        print(f"{word}: {count}")


if __name__ == "__main__":
    text = load_text("./extra/prueba.txt")
    counts = count_words(text)
    display_results(counts)