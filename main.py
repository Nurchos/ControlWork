monday = int(input('веддите расход за понедельник'))
Tuesday = int(input('веддите расход за вторник'))
Wednesday = int(input('веддите расход за среду'))
Thursday = int(input('веддите расход за четверг'))
Friday = int(input('веддите расход за пятницу'))
Saturday = int(input('веддите расход за субботу'))
sunday = int(input("Введите расходы за воскресенье: "))

days = monday + Tuesday + Wednesday + Thursday + Friday + Saturday + sunday

division = days / 7
average_expense_rounded = round(division, 1)

print(f"Общая сумма расходов: {days}")
print(f"Средний расход в день: {average_expense_rounded}")
