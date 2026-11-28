#просим ввести строку
text = input('Введите строку: ')

#получаем массив символов
words = text.split()

#заводим строку аббревиатуры и добавляем в неё первую букву каждого подходящего слова
acronym = ''
for word in words:
    if len(word) >= 3:
        acronym += word[0]

#выводим в заглавном виде
print(acronym.upper())