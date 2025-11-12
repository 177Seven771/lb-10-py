import os

file_name_2 = "providers.txt"
data_2 = [
    "ProNet;Standard;300;Ні;0;9-17 год",
    "GigaLink;Premium;500;Так;150;цілодобова",
    "Speedy;Basic;250;Так;50;9-17 год",
    "SkyNet;Business;700;Так;200;цілодобова",
    "DataWave;Standard Plus;350;Ні;0;цілодобова"
]

with open(file_name_2, 'w', encoding='utf-8') as f:
    for line in data_2:
        f.write(line + '\n')

print(f"\n--- Створено тестовий файл: {file_name_2} ---")

providers_data = []

try:
    with open(file_name_2, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(';')
            if len(parts) == 6:
                provider = parts[0]
                package = parts[1]
                pkg_cost = float(parts[2])
                add_service = parts[3]
                add_cost = float(parts[4])
                support = parts[5]
                providers_data.append((provider, package, pkg_cost, add_service, add_cost, support))

    if not providers_data:
        print("Файл порожній.")
    else:
        
        found_providers = []
        for data in providers_data:
            provider, package, pkg_cost, add_service, add_cost, support = data
            if support.strip() == "цілодобова" and add_service.strip() == "Так":
                total_cost = pkg_cost + add_cost
                found_providers.append((provider, package, total_cost))

        print("\n--- Умова пошуку (цілодобова підтримка + дод. послуги) ---")
        if not found_providers:
            print("Провайдерів, що відповідають умові, не знайдено.")
        else:
            
            found_providers.sort(key=lambda x: x[1])
            
            print("\n--- Впорядковано за назвою пакету ---")
            for provider, package, total_cost in found_providers:
                print(f"Провайдер: {provider}, Пакет: {package}")

            print("\n--- Розрахунок (загальна вартість послуг) ---")
            for provider, package, total_cost in found_providers:
                print(f"Провайдер: {provider} (Пакет: {package}) - Загальна вартість: {total_cost:.2f} грн")

except FileNotFoundError:
    print(f"Помилка: Файл '{file_name_2}' не знайдено.")
except Exception as e:
    print(f"Виникла помилка: {e}")