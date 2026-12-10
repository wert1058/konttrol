import requests
import re
1. Ссылка на API каталога оперативной памяти
URL = "https://catalog.onliner.by/sdapi/catalog.api/search/dram"
2. Скачиваем данные (Onliner отдает их в формате JSON)
response = requests.get(URL)
data = response.json()
3. Достаем список товаров
products = data.get("products", [])

best = None  # Здесь будем хранить лучший товар
4. Перебираем каждый товар из списка
for p in products:
name = p.get("name", "")
# Берем минимальную цену (в BYN)
price_str = p.get("prices", {}).get("min")

# Если цены нет, пропускаем этот товар
if not price_str:
    continue

# Переводим цену в число (на всякий случай меняем запятую на точку)
price = float(price_str.replace(",", "."))

# 5. Ищем объем в названии (например, "8 ГБ", "16GB")
# [ГгGg] и [БбBb] означают, что подойдут и русские, и английские буквы
match = re.search(r'(\d+)\s*[ГгGg][БбBb]', name)
if not match:
    continue  # Если объем не написан в названии, пропускаем

volume = int(match.group(1))       # Получаем число гигабайт
price_per_gb = price / volume      # Считаем цену за 1 ГБ

# 6. Если этот товар выгоднее предыдущего лучшего — запоминаем его
if best is None or price_per_gb < best["per_gb"]:
    best = {
        "name": name,
        "price": price,
        "volume": volume,
        "per_gb": price_per_gb,
    }
7. Выводим результат на экран
if best:
print("=" * 40)
print("🥇 САМАЯ ВЫГОДНАЯ ОПЕРАТИВКА (ЦЕНА ЗА ГБ):")
print("=" * 40)
print(f"Название: {best['name']}")
print(f"Цена: {best['price']} BYN")
print(f"Объём: {best['volume']} ГБ")
print(f"Цена за 1 ГБ: {round(best['per_gb'], 2)} BYN")
print("=" * 40)
else:
print("Не удалось найти подходящие товары с ценой и объемом.")
