days_in_mounth = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
result = []
pos = 0
with open('input.txt', 'r', encoding='utf-8') as f:
    data = f.readlines()
    steps = [int(line.strip()) for line in data]

    for mounth in days_in_mounth:
        summa = 0
        for day in range(mounth):
            summa += steps[pos + day]

        average = summa / mounth
        result.append(str(average))
        pos += mounth

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(result))
