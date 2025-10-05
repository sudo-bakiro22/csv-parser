import csv
import io
from collections import Counter

def analyze_csv(csv_content):
    # Чтение CSV из строки
    csv_file = io.StringIO(csv_content)
    reader = csv.DictReader(csv_file)
    data = list(reader)
    headers = reader.fieldnames

    print("Анализ CSV-файла:")
    print(f"Количество строк: {len(data)}")
    print(f"Столбцы: {', '.join(headers)}")

    for header in headers:
        print(f"\nАнализ столбца '{header}':")
        values = [row[header] for row in data]
        unique_values = set(values)
        print(f"  Уникальных значений: {len(unique_values)}")

        # Попытка преобразовать в числа для числовых столбцов
        try:
            numeric_values = [float(val) for val in values if val]
            if numeric_values:
                print(f"  Минимальное значение: {min(numeric_values)}")
                print(f"  Максимальное значение: {max(numeric_values)}")
                print(f"  Среднее значение: {sum(numeric_values) / len(numeric_values):.2f}")
        except ValueError:
            # Подсчет частоты для нечисловых столбцов
            value_counts = Counter(values)
            most_common = value_counts.most_common(3)
            print("  Наиболее частые значения:")
            for value, count in most_common:
                print(f"    {value}: {count} раз")

def main():
    # Пример CSV-контента
    sample_csv = """name,age,city
Alice,25,New York
Bob,30,Los Angeles
Charlie,35,Chicago
Diana,28,New York"""
    
    print("Анализ следующего CSV-контента:")
    print(sample_csv)
    print("\nРезультаты анализа:")
    analyze_csv(sample_csv)

if __name__ == "__main__":
    main()
