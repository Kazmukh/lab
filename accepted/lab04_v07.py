# Прежнее правило (ЛР №3): для пар (устройство, PASS/FAIL) ищем самую длинную серию FAIL у одного устройства.
# PASS сбрасывает серию своего устройства, события других устройств её не прерывают.
# Новое правило (ЛР №4): добавлен статус SKIP, он не прибавляет FAIL и не обрывает серию устройства.
# Возвращает (код устройства, длина) самой длинной серии, при равной длине берётся меньший код; серия с одним FAIL имеет длину 1.
# Если FAIL нет вообще, возвращает None.

def solve(events):
    streak = {}
    best = None

    for device, result in events:

        if result == "SKIP":
            continue

        if result == "FAIL":
            streak[device] = streak.get(device, 0) + 1
            length = streak[device]
            if best is None:
                best = (device, length)
            elif length > best[1]:
                best = (device, length)
            elif length == best[1] and device < best[0]:
                best = (device, length)

        else:
            streak[device] = 0

    return best


print(solve([('A', 'FAIL'), ('A', 'SKIP'), ('A', 'FAIL')])) #→ ('A', 2)

print(solve([('B', 'FAIL'), ('A', 'FAIL'), ('B', 'FAIL'), ('A', 'PASS')])) #→ ('B', 2)

print(solve([('A', 'FAIL'), ('A', 'SKIP'), ('A', 'FAIL'), ('A', 'PASS'), ('A', 'SKIP'), ('A', 'FAIL')])) #→ ('A', 2)
