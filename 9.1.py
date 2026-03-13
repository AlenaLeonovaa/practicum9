with open('input.txt', 'w', encoding='utf-8') as f:
    f.write(input())

with open('input.txt', 'r', encoding='utf-8') as f:
    text = f.read()
    text_upper = text.upper()

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(text_upper)
