# ЛР №5. Журнал команд и аналитика. Вариант 07 «Загруженность станций».
# Казмуханбетов Азат Зайдуллаевич, Т118.
#
# ВХОД
#   system_load(commands, k): commands - список команд, k - нужное число разных устройств на станции.
#   Формат команд (кортежи):
#     ('ADD', id, t, (станция, устройство))   добавить запись
#     ('EDIT', id, t, (станция, устройство))  заменить время и содержимое действующей записи
#     ('DROP', id)                            удалить действующую запись
#     ('REPORT',) или ('REPORT', L, R)        отчёт по всем записям или по записям с L <= t < R
#     ('CHECK',) или ('CHECK', L, R)          контрольный показатель отчёта
#   id - целое >= 1, t - целое >= 0. Станции и устройства - строки (регистр важен).
#
# ВЫХОД
#   Список ответов: один ответ на каждую команду.
#   ADD / EDIT / DROP -> True или False.
#   REPORT -> список пар (станция, число разных устройств) только для станций с ровно k устройствами,
#             отсортированный по коду станции; [] если таких нет; None если L >= R.
#   CHECK  -> отсортированный список кодов станций из отчёта; [] если отчёт пуст; None если L >= R.
#
# ХРАНЕНИЕ
#   journal - список записей [id, t, запись]. Порядок списка = порядок успешных ADD.
#   EDIT меняет t и запись внутри того же элемента, поэтому позиция не меняется.
#   DROP убирает элемент из списка.
#   used_ids - список всех ID, которые уже успешно добавляли (даже удалённых).
#   Сравнение двух структур для журнала:
#     1) список [id, t, запись] (выбран): запись по ID ищется перебором, порядок добавления
#        сохраняется сам собой.
#     2) словарь {id: [t, запись]}: запись по ID находится сразу, порядок добавления тоже
#        сохраняется (в Python словарь помнит порядок вставки, а замена значения его не меняет).
#   Я выбрал список, потому что он проще и записей в журнале немного.
#
# ШАГИ ДВУХ СПОСОБОВ ОТЧЁТА (оба работают с одними и теми же отобранными записями)
#   Общий шаг 0: отобрать записи. Без периода берём все, с периодом - только L <= t < R,
#   в порядке добавления. Если L >= R, отчёта нет (None).
#   Способ 1 (группировка за один проход, основной):
#     1. Один раз пройти по записям.
#     2. Для каждой станции хранить множество устройств (повтор не добавляется).
#     3. Оставить станции, у которых в множестве ровно k устройств, отсортировать по коду.
#   Способ 2 (повторный перебор):
#     1. Пройти по записям и собрать список кодов станций без повторов.
#     2. Для каждой станции заново пройти по ВСЕМ записям и собрать её устройства без повторов.
#     3. Оставить станции с ровно k устройствами, пары идут по коду станции.
#
# ВЫБОР И СРАВНЕНИЕ
#   Для REPORT и CHECK основной способ 1: каждая запись читается один раз.
#   Способ 2 читает записи заново для каждой станции, зато в каждый момент держит
#   устройства только одной станции. Я бы выбрал его, если станций мало, а памяти
#   на группы всех станций сразу не хватает. Конкретная разница показана в demo_difference().


def select_records(journal, command):
    # Общий шаг 0: отбор записей. Возвращает список записей (станция, устройство) или None.
    if len(command) == 3:
        l = command[1]
        r = command[2]
        if l >= r:
            return None
        records = []
        for entry in journal:
            if l <= entry[1] < r:  # entry[1] это t
                records.append(entry[2])
        return records
    records = []
    for entry in journal:
        records.append(entry[2])
    return records


def report_group(records, k):
    # Способ 1: группировка за один проход.
    stations = {}
    for station, device in records:
        if station not in stations:
            stations[station] = set()
        stations[station].add(device)

    result = []
    for station in sorted(stations):
        if len(stations[station]) == k:
            result.append((station, len(stations[station])))
    return result


def report_scan(records, k):
    # Способ 2: для каждой станции заново перебираем все записи.
    codes = []
    for station, device in records:
        if station not in codes:
            codes.append(station)
    codes.sort()

    result = []
    for code in codes:
        devices = []
        for station, device in records:
            if station == code and device not in devices:
                devices.append(device)
        if len(devices) == k:
            result.append((code, len(devices)))
    return result


def get_report(journal, command, k, method):
    records = select_records(journal, command)
    if records is None:
        return None
    return method(records, k)


def get_check(journal, command, k, method):
    report = get_report(journal, command, k, method)
    if report is None:
        return None
    codes = []
    for station, count in report:
        codes.append(station)
    return codes


def system_load(commands, k, method=report_group):
    journal = []
    used_ids = []
    answers = []
    for command in commands:
        name = command[0]
        if name == 'ADD':
            if command[1] not in used_ids:
                used_ids.append(command[1])
                journal.append([command[1], command[2], command[3]])  # id, t, запись
                answers.append(True)
            else:
                answers.append(False)

        elif name == 'EDIT':
            found = False
            for entry in journal:
                if entry[0] == command[1]:
                    entry[1] = command[2]
                    entry[2] = command[3]
                    found = True
                    break
            answers.append(found)

        elif name == 'DROP':
            found = False
            for entry in journal:
                if entry[0] == command[1]:
                    journal.remove(entry)
                    found = True
                    break
            answers.append(found)

        elif name == 'REPORT':
            answers.append(get_report(journal, command, k, method))

        elif name == 'CHECK':
            answers.append(get_check(journal, command, k, method))

        else:
            answers.append(None)

    return answers


if __name__ == '__main__':
    # Проверка А: готовая цепочка карточки (k=1)
    a = [('ADD', 1, 1, ('B', 'X')), ('ADD', 2, 2, ('A', 'X')), ('ADD', 3, 3, ('B', 'X')), ('ADD', 4, 1, ('A', 'Y')),
         ('REPORT',), ('REPORT', 1, 3), ('CHECK',), ('CHECK', 1, 3)]
    print(system_load(a, 1))  # → [True, True, True, True, [('B', 1)], [('B', 1)], ['B'], ['B']]
    print(system_load(a, 1, report_scan))  # → [True, True, True, True, [('B', 1)], [('B', 1)], ['B'], ['B']]

    # Проверка Б: свои EDIT и DROP, отчёт до и после изменения разный (k=2)
    b = [('ADD', 1, 1, ('A', 'X')), ('ADD', 2, 2, ('A', 'Y')), ('ADD', 3, 3, ('B', 'X')), ('ADD', 4, 4, ('B', 'Z')),
         ('REPORT',), ('EDIT', 2, 2, ('A', 'X')), ('REPORT',), ('CHECK',), ('DROP', 3), ('REPORT',)]
    print(system_load(b, 2))  # → [True, True, True, True, [('A', 2), ('B', 2)], True, [('B', 2)], ['B'], True, []]
    print(system_load(b, 2, report_scan))  # → [True, True, True, True, [('A', 2), ('B', 2)], True, [('B', 2)], ['B'], True, []]

    # Проверка В: два отказа, повтор ID и отсутствующий ID (k=1)
    v = [('ADD', 1, 1, ('A', 'X')), ('REPORT',), ('ADD', 1, 2, ('B', 'Y')), ('DROP', 9), ('REPORT',),
         ('ADD', 2, 2, ('B', 'Y')), ('REPORT',)]
    print(system_load(v, 1))  # → [True, [('A', 1)], False, False, [('A', 1)], True, [('A', 1), ('B', 1)]]
    print(system_load(v, 1, report_scan))  # → [True, [('A', 1)], False, False, [('A', 1)], True, [('A', 1), ('B', 1)]]

    # Проверка Г: у каждой станции больше k устройств, есть дубликаты, и неверный период (k=1)
    g = [('ADD', 1, 1, ('A', 'X')), ('ADD', 2, 2, ('A', 'Y')), ('ADD', 3, 3, ('A', 'X')), ('ADD', 4, 1, ('B', 'X')),
         ('ADD', 5, 2, ('B', 'Z')), ('REPORT',), ('CHECK',), ('REPORT', 3, 1), ('CHECK', 3, 1)]
    print(system_load(g, 1))  # → [True, True, True, True, True, [], [], None, None]
    print(system_load(g, 1, report_scan))  # → [True, True, True, True, True, [], [], None, None]

    # Разница способов на примере из проверки А, REPORT(): записи 4, станции B и A
    # Способ 1: 4 просмотра (каждая запись один раз)
    # Способ 2: 4 просмотра, чтобы найти станции, и ещё по 4 на каждую станцию: 4 + 2 * 4 = 12

    d = [('ADD', 1, 1, ('A', 'B')), ('ADD', 1, 1, ('A', 'B'))]
    print(system_load(d, 1))
    print(system_load(d, 1, report_scan))
