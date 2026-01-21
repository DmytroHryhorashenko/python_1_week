# name = "Dmytro"
# age = 34
# print(f"My name {name}, i am {age} years old")
#
# name = "Марія"
# age = 25
# weight = 60.5
# is_student = True
#
# print(f"Імя: {name}, скільки років: {age}, яка вага: {weight} кг, статус студента: {is_student}")
#
# languages = ["Python", "Java", "JavaScript"]
#
# languages = ["Python", "Java", "JavaScript"]
# languages.insert(2, "C++")
# print(languages)
#
# languages = ["Python", "Java", "C++", "JavaScript"]
# languages.remove("Java")
# print(languages)
#

language = {"name": 'Python', "version": 3.11}
language["version"] = 3.12
language["year"] = 1991
print(language)

condition = 0

if condition == 0:
    value = 10

    condition = 0

    if condition != 0:  # змінена умова
        value = 10
    else:
        value = 20

languages = ["Python", "Java", "C++", "JavaScript"]
for language in languages:
    print(language)




sentence = "The quick brown fox jumps over the lazy dog"
length = 0

for i in sentence:
    if i != " ":
        length = length + 1

print(length)

