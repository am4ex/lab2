import re
import urllib.request

expression = r'(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d'


def correct_time(a):

    return re.fullmatch(expression, a)


def find_in_url(url):

    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        web = response.read().decode('utf-8', errors='ignore')

    found = sorted(re.findall(expression, web))
    return found


def find_in_file(str):

    with open(str, "r", encoding="utf-8") as file:
        text = file.read()

    found = re.findall(expression, text)
    return found


if __name__ == "__main__":
    
    choice = input("1 — проверить ввод, 2 — поиск по URL, 3 — поиск в файле: ")

    if choice == "1":
        a = input("Введите время (ЧЧ:ММ:СС): ")
        if correct_time(a):
            print("Корректно")
        else:
            print("Некорректно")

    elif choice == "2":
        a = input("Введите URL: ")
        times = find_in_url(a)
        if times:
            print("Найденные времена:")
            for t in set(times):
                print(t)
        else:
            print("Времена не найдены")

    elif choice == "3":
        a = input("Введите путь к файлу: ")
        times = find_in_file(a)
        if times:
            print("Найденные времена:")
            for t in set(times):
                print(t)
        else:
            print("Времена не найдены.")

    else:
        print("Конец")