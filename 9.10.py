def day_in_year(date):
    day, month = map(int, date.split('.'))
    months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return sum(months[:month-1]) + day

with open('input.txt', 'r', encoding='utf-8') as in_file:
    lines = in_file.readlines()
    today = day_in_year(lines[0].strip())
    cell = int(lines[1].strip())
    result = []

    for line in lines[2:]:
        if line.strip(): # Проверяем, что строка не пустая
            inf = line.split(' ')
            number = int(inf[0])
            date = day_in_year(inf[1])

            if today - date > 3:
                result.append(str(number) + '\n')

with open('output.txt', 'w', encoding='utf-8') as out_file:
    out_file.writelines(result)
