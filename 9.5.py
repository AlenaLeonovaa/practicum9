try:
    with open('input.txt', 'r', encoding='utf-8') as in_file:
        with open('output.txt', 'w', encoding='utf-8') as out_file:
            lines = in_file.readlines()
            result = int(lines[0]) / int(lines[1]) + int(lines[2])
            out_file.write(str(result))
except ValueError:
    with open('output.txt', 'w', encoding='utf-8') as out_file:
        out_file.write('data error')

except ZeroDivisionError:
    with open('output.txt', 'w', encoding='utf-8') as out_file:
        out_file.write('division by 0')
