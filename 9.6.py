with open('input.txt', 'r', encoding='utf-8') as in_file:
    lines = in_file.readlines()

    try:
        nomber = int(lines[0].strip())
        if len(lines[1:]) == nomber:
            result = 'yes'
        else:
            result = 'no'
    except ValueError:
        result = 'ERROR'

with open('output.txt', 'w', encoding='utf-8') as out_file:
    out_file.write(result)
