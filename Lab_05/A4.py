import re
from itertools import zip_longest

#задаём метод преобразования сжатой строки в развёрнутую
def decompress(text):
    #с помощью регулярных выражений ищем пары "число-буква" или просто символ "буква"
    pairs = re.findall(r'(\d*)(\D)', text)

    #собираем строку результата, проходимся по каждому найденному элементу поиска
    result = ''
    for num, char in pairs:
        #если число было перед буквой прибавляем к строке количество букв равное числу,
        #иначе прибавляем 1 букву
        multiplier = int(num) if num else 1
        result += char * multiplier

    return result

input_string = 'Введите имя файла последовательностей аминокислот: '

#открываем файл последовательностей
while True:
    #просим ввести имя
    name = input(input_string)

    #если файл существует — открываем его и записываем его строки в список,
    #если нет — просим ввести имя заново
    try:
        with open(name, 'r') as file1:
            sequences = file1.read().splitlines()

        break
    except FileNotFoundError:
        input_string = f'Файл {name} не существует, создайте этот файл или введите другое имя: '

#если в имени файла есть число, берём его как номер файла, если чисел несколько, берём самое первое,
#если нет, то номер файла равен None
num1 = re.findall(r'\d+', name)[0] if re.findall(r'\d+', name) else None

input_string = 'Введите имя файла команд: '

#открываем файл команд
while True:
    #просим ввести имя
    name = input(input_string)

    #если файл существует — открываем его и записываем его строки в список,
    #если нет — просим ввести имя заново
    try:
        with open(name, 'r') as file2:
            commands = file2.read().splitlines()

        break
    except FileNotFoundError:
        input_string = f'Файл {name} не существует, создайте этот файл или введите другое имя: '

#также и с этим файлом
num2 = re.findall(r'\d+', name)[0] if re.findall(r'\d+', name) else None

#использоваться будет только первый номер, поэтому, если нужно, редактируем только его,
#сообщаем пользователю, какой номер файла будет использован если номера не одинаковы или не являются числами
if num1 is None and num2 is None:
    num1 = 0
    print('В именах файлов нет номеров, будет использован номер 0')
elif num1 is None:
    num1 = num2
    print('В имени файла последовательностей нет номера, будет использован номер файла команд')
elif num2 is None:
    print('В имени файла команд нет номера, будет использован номер файла последовательностей')
elif num1 != num2:
    print('В именах файлов отличаются номера, будет использован номер файла последовательностей')

#инициализируем списки данных
proteins = []
organisms = []
aminoacid_sequences = []
output = []

#читаем значения каждой строки двух файлов и записываем их в нужные списки
for line in sequences:
    proteins.append(line.split('\t')[0])
    organisms.append(line.split('\t')[1])
    aminoacid_sequences.append(decompress(line.split('\t')[2])) #расшифровываем каждую строку

#сразу формируем вывод, выполняя нужные команды
output.append('Dikevich Egor')
output.append('Genetic Searching')
output.append('-' * 74)
for i in range(len(commands)):
    #получаем команду
    command = commands[i].split('\t')[0]

    #собираем строку с номером операции, названием команды и аргументами для вывода:
    #количество аргументов разное, заранее известны только номер операции и имя команды
    string = f'{(i + 1):0>3}   {command}   '

    #проверяем имя команды
    if command == 'search':
        #получаем искомую последовательность, сразу расшифровываем её
        sequence = decompress(commands[i].split('\t')[1])

        #завершаем строку аргументом и добавляем её в вывод
        string += sequence
        output.append(string)
        output.append('organism' + (' ' * 22) + 'protein')

        #перебираем каждую последовательность аминокислот
        found = 0

        for j in range(len(aminoacid_sequences)):
            if sequence in aminoacid_sequences[j]:
                output.append(f'{organisms[j]: <29} {proteins[j]}')
                found += 1

        if found == 0:
            output.append('NOT FOUND')
    elif command == 'diff':
        #получаем имена белков для сравнения
        protein1 = commands[i].split('\t')[1]
        protein2 = commands[i].split('\t')[2]

        #завершаем строку аргументами и добавляем её в вывод
        string += f'{protein1}   {protein2}'
        output.append(string)
        output.append('amino-acids difference:')

        #если оба белка найдены
        if protein1 in proteins and protein2 in proteins:
            #получаем цепочки аминокислот для сравнения
            sequence1 = aminoacid_sequences[proteins.index(protein1)]
            sequence2 = aminoacid_sequences[proteins.index(protein2)]

            #получаем количество отличий в цепочках
            diffs = sum(a != b for a, b in zip_longest(sequence1, sequence2))

            #добавляем его в вывод
            output.append(diffs)
        #если нет, сравнение невозможно, добавляем в вывод ненайденный белок
        else:
            substring = 'MISSING: '

            #проверяем каждый белок на отсутствие
            missing = [p for p in (protein1, protein2) if p not in proteins]

            #собираем список отсутствующих белков через разделительную строку
            substring += ', '.join(missing)

            output.append(substring)
    elif command == 'mode':
        #получаем имя проверяемого белка
        protein = commands[i].split('\t')[1]

        #завершаем строку аргументом и добавляем её в вывод
        string += protein
        output.append(string)
        output.append('amino-acid occurs:')

        #если белок найден
        if protein in proteins:
            #получаем последовательность аминокислот
            sequence = aminoacid_sequences[proteins.index(protein)]

            #ищем самую частую аминокислоту в последовательности:
            #сортируем буквы в строке по алфавиту для того, чтобы, если разные аминокислоты будут найдены
            #одинаковое количество раз, то была выведена первая по алфавиту
            most_common = max(sorted(set(sequence)), key=sequence.count)
            count = sequence.count(most_common)

            #добавляем в вывод
            output.append(f'{str(most_common): <10} {count}')
        #если нет, указываем, что он не найден
        else:
            output.append(f'MISSING: {protein}')

    output.append('-' * 74)

#формируем файл вывода
with open(f'genedata.{num1}.txt', 'w') as file3:
    for line in output:
        file3.write(f'{line}\n')