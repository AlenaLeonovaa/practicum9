import os

os.makedirs('simple', exist_ok=True)
result = []

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for index, line in enumerate(lines):
        if (index + 1) % 2 == 0:
            result.append(line)

with open('simple/output.txt', 'w', encoding='utf-8') as f:
    f.writelines(result)
