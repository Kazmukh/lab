# Вход: statuses (list[str]) - список статусов, каждый элемент "PASS" или "FAIL".
#       Список может быть пустым.
# Выход: int - длина самой длинной серии "FAIL" подряд.
#        Если FAIL нет или список пуст, возвращается 0.
#
# Структура данных: две целочисленные переменные (int).
# count - длина текущей серии FAIL, record - лучший результат за весь проход.
# Список или словарь не нужны: хватает одного прохода по списку,
# прошлые элементы помнить не требуется.
#
# Алгоритм:
# 1. Задаём count = 0 и record = 0.
# 2. Идём по списку циклом for, элемент за элементом.
# 3. Если элемент FAIL, увеличиваем count на 1.
# 4. Если элемент PASS, серия прервалась, обнуляем count.
# 5. После каждого элемента, если count больше record, записываем record = count.
#    Так серия в конце списка тоже учитывается.
# 6. После цикла возвращаем record.

def longest_fail_run(statuses):
    count = 0
    record = 0
    start = 0
    for i in range(len(statuses)):
        status = statuses[i]
        if status == "FAIL":
            count += 1
        else:
            count = 0
        if count > record:
            record = count
            start = i - count
    return record, start

print(longest_fail_run(["FAIL", "FAIL", "PASS", "FAIL"]))
print(longest_fail_run([]))
print(longest_fail_run(["PASS", "PASS", "FAIL", "FAIL", "FAIL"]))
