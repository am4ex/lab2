import re
import urllib.request


expression = r'(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d'


def CorrectTime(s):

    return re.fullmatch(expression, s)


def FindInUrl(s):

    req = urllib.request.Request(s, headers={"User-Agent": "Mozilla/5.0"})

    with urllib.request.urlopen(req) as r:
        web = r.read().decode('utf-8', errors='ignore')

    found =  sorted(re.findall(expression, web)) 

    return found


def FindInFile(s):

    with open(s, "r", encoding="utf-8") as f:
        text = f.read()

    found = re.findall(expression, text)

    return found


if __name__ == "__main__":

    choice = input("1 — проверить ввод, 2 — поиск по URL, 3 — поиск в файле: ")

    if choice == "1":
        s = input("Введите время (ЧЧ:ММ:СС): ")

        if CorrectTime(s):
            print("Корректно")
        else:
            print("Некорректно")

    elif choice == "2":

        s = input("Введите URL: ")

        if FindInUrl(s):
            print("Найденные времена:")
            for i in set(FindInUrl(s)):
                print(i)
        else:
            print("Времена не найдены")

    elif choice == "3":

        s = input("Введите путь к файлу: ")

        if FindInFile(s):
            print("Найденные времена:")
            for i in set(FindInFile(s)):
                print(i)
        else:
            print("Времена не найдены.")
        
    else: 
        print("Конец")


