with open('input.txt', 'r', encoding='utf-8') as f:
    with open('output.txt', 'w', encoding='utf-8') as out_file:
        text = f.read()
        for line in text.splitlines():
            if len(line) > 20:
                out_file.write(line + "\n")
