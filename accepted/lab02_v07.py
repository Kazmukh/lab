"""
Вход: список команд. Каждая команда это кортеж:
("записать", устройство, "PASS"/"FAIL"), ("сбросить", устройство), ("сводка", устройство).

Выход: список ответов по порядку команд. На "записать" всегда True,
на "сбросить" True или False, на "сводка" пара (всего FAIL, FAIL подряд в конце).

Алгоритм: завожу словарь, где у каждого устройства лежат два числа:
сколько всего было FAIL и сколько FAIL идёт подряд в конце.
Расскажу команды по порядку
- "записать": если устройства ещё нет, даю ему [0, 0].
  При FAIL увеличиваю оба числа, при PASS обнуляю только серию.
- "сбросить": если устройство есть в словаре, удаляю его и отвечаю True,
  если нет, отвечаю False и ничего не трогаю.
- "сводка": если устройство есть, отдаю его два числа, если нет, отдаю (0, 0).
В конце возвращаю список ответов.
"""

def process(commands):
    slovar = {}
    spisok = []

    for command in commands:
        name = command[0]
        device = command[1]

        if name == "записать":
            result = command[2]
            if device not in slovar:
                slovar[device] = [0, 0]
            if result == "FAIL":
                slovar[device][0] += 1
                slovar[device][1] += 1
            else:
                slovar[device][1] = 0
            spisok.append(True)

        elif name == "сводка":
            if device in slovar:
                spisok.append((slovar[device][0], slovar[device][1]))
            else:
                spisok.append((0, 0))

        elif name == "сбросить":
            if device in slovar:
                del slovar[device]
                spisok.append(True)
            else:
                spisok.append(False)

    return spisok


print(process(  [
    ("сбросить", "A",),
    ("сбросить", "B",),
    ("сбросить", "A",),
    ("сбросить", "A",),
    ("сбросить", "A",),
    ("сбросить", "A")
]))   # TEST 1  [True, True, True, True, True, (3, 2), True, (1, 1), (0, 0)]

print(process( [
    ("записать", "A", "PASS"),
    ("сводка", "A"),
    ("сбросить", "A"),
    ("сбросить", "A"),
])) # TEST 2  [True, (0, 0), True, False]

print(process( [
    ("записать", "X", "FAIL"),
    ("записать", "X", "FAIL"),
    ("записать", "X", "PASS"),
    ("сводка", "X"),
    ("записать", "S", "PASS"),
    ("сводка", "X"),
])) # TEST 3  [True, True, True, (2, 0), True, (3, 1)] 2
