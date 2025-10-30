#Попроси пользователя ввести строку и выведи её длину.
length = input("Введи строку: ")
print(len(length))

#Попроси пользователя ввести строку.
#Выведи её в верхнем (upper()) и нижнем (lower()) регистре.
enterStroke1 = input("Введи строку: ")
print(enterStroke1.upper(), enterStroke1.lower())

#Попроси ввести имя и фамилию.
#Объедини их в одну строку и выведи результат.
enterName = input("Введите имя: ")
enterFamilia = input("Введите фамилию: ")
print(enterName + enterFamilia)

#Попроси пользователя ввести строку.
#Выведи первый и последний символ строки, а также символ посередине.
enterStroke2 = input("Введи строку: ")
first = enterStroke2[0]
last = enterStroke2[-1]
middle = enterStroke2[len(enterStroke2) // 2]
print(f"Первый символ: {first}")
print(f"Средний символ: {middle}")
print(f"Последний символ: {last}")

#Попроси ввести строку.
#Выведи:
#первые 3 символа,
#последние 3 символа,
#строку без первого и последнего символа.
enterStroke3 = input("Введи строку: ")
print("Первые 3 символа:", enterStroke3[:3])
print("Последние 3 символа:", enterStroke3[-3:])
print("Без первого и последнего:", enterStroke3[1:-1])

#Попроси пользователя ввести строку и подстроку.
#Определи, встречается ли подстрока в строке, и выведи результат (True или False).
enterStroke4 = input("Введи строку: ")
subStroke = input("Введи подстроку: ")
print(subStroke in enterStroke4)

#Попроси ввести строку.
#Замените все пробелы на символ _ и выведите результат.
enterStroke5 = input("Введи строку: ")
print(enterStroke5.replace(" ", "_"))

#Попроси ввести предложение.
#Разделите его на слова (split()) и затем соедините обратно через запятую (join()).
enterPred = input("Введи предложение: ")
words = enterPred.split()
print(words)
result = ",".join(words)
print(result)

#Попроси пользователя ввести строку.
#Посчитай, сколько раз встречается символ a (или любой другой символ).
enterStroke6 = input("Введи строку: ")
count = enterStroke6.count("а")
print("Количество символов 'а':", count)

#Попроси пользователя ввести строку, содержащую числа, например "123 456 789".
#Раздели строку на числа и выведи их сумму.
enterStroke7 = input("Введи строку 123 456 789: ")
numbers = enterStroke7.split()
numbers = [int(num) for num in numbers]

print("Сумма чисел:", sum(numbers))
