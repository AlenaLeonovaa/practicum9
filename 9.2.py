with open('input.txt', 'r', encoding='utf-8') as in_file:
    with open('output.txt', 'w', encoding='utf-8') as out_file:
        text = in_file.read()
        for line in text.splitlines():
            if line[0].lower() == "a":
                out_file.write(f"{line}\n")
