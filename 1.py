import os

file_name_1 = "employees.txt"
data_1 = [
    "Петренко Іван Олексійович;30000;1985",
    "Ковальчук Марія Іванівна;45000;1990",
    "Сидоренко Петро Васильович;52000;1988",
    "Романенко Ольга Сергіївна;48000;1992",
    "Мельник Василь Петрович;55000;1980"
]

with open(file_name_1, 'w', encoding='utf-8') as f:
    for line in data_1:
        f.write(line + '\n')

print(f"--- Створено тестовий файл: {file_name_1} ---")

employees = []
total_salary = 0

try:
    with open(file_name_1, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(';')
            if len(parts) == 3:
                full_name = parts[0]
                salary = float(parts[1])
                employees.append((full_name, salary))
                total_salary += salary
    
    if not employees:
        print("Файл порожній або дані некоректні.")
    else:
        average_salary = total_salary / len(employees)
        print(f"Середній оклад по фірмі: {average_salary:.2f}")
        
        print("\nПрацівники з окладом вище середнього:")
        found = False
        for name, salary in employees:
            if salary > average_salary:
                print(name)
                found = True
        
        if not found:
            print("Таких працівників не знайдено.")

except FileNotFoundError:
    print(f"Помилка: Файл '{file_name_1}' не знайдено.")
except Exception as e:
    print(f"Виникла помилка: {e}")