word = input("Введите слово или фразу:")
count = 0
for char in word:
    if char.isalpha():  # проверяем, является ли символ буквой
        count += 1

print("Количество букв:", count)