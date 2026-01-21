from dataclasses import replace

sentence = "The quick brown fox jumps over the lazy dog"
length = 0

for i in sentence:
    if i != " ":
        length = length + 1

print(length)


N = 10
sum_squares = 0
i = 1
while i <=N:
    sum_squares = sum_squares +i * i
    i = i + 1

print(f"The sum of the squares of numbers from 1 to {N} is {sum_squares}")


def function():
    print("Hello world!")

message = "Hello world!"
def function():
    print(message)


N = 10

def function(n):
    sum_squares = 0
    i = 1
    while i <= n:
        sum_squares = sum_squares + i * i
        i = i + 1
    return sum_squares


result = function(N)

print(result)





# Припустимо, що у нас є такі змінні
first_name = "John"
last_name = "Doe"

# Створюємо функцію
def get_initials(first_name, last_name):
    # Беремо першу літеру імені і додаємо крапку
    initial = first_name[0] + "."
    # Повертаємо рядок у форматі "Прізвище І."
    return last_name + " " + initial

# Викликаємо функцію та зберігаємо результат у змінну
formatted_name = get_initials(first_name, last_name)

print(formatted_name)


first = "Python"
second = "python"


def compare(str65, str66):
    return str65.lower() == str66.lower()

result = compare(first, second)
print(result)

text = "Hello, world! Welcome to the world of Python."

position = text.find("world")

updated_text = text.replace("world", "planet")
print(updated_text)







product_name = "Coffe Maker"
product_price = 7500.50
product_quantity = 15

def format_product_info(name, price, quantity):
    return f"Product: {name}, Price: {price}, Quantity: {quantity}pcs."
product_info = format_product_info(product_name, product_price, product_quantity)
print(product_info)
class Car:
    vehicle_type = "Automobile"

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def get_info(self):
        return f"{self.year} {self.make} {self.model}, Type: {Car.vehicle_type}"

car_ford = Car("Ford", "Mustang", 2022)
car_toyota = Car("Toyota", "Corolla", 2021)
print(car_ford.get_info())
print(car_toyota.get_info())

name = "Dmytro"
age = 34
print(name, age)


first = 10
second = 5
expression = ((first + second) ** 3 + (first - second) * 2) // 3
print(expression)


data = []

data.append(1)
data.append("python")
data.append(3.11)

print(data)


data = [1, 3.11]
some_data = ['python']
data.extend(some_data)
data.insert(1, "python")
data.reverse()
print(data)


# Створюємо порожній словник
data = {}

# Додаємо пари ключ:значення
data["order"] = 1        # ключ "order", значення ціле число
data["lang"] = "python"  # ключ "lang", значення рядок
data["version"] = 3.11   # ключ "version", значення дійсне число

# Перевірка
print(data)


data = {}
info = {"status": "student", "school": "GoIT"}

data["name"] = "Димон"
data["age"] = 34
data["hobbies"] = ["читаю", "бігаю"]

age = data.get("age")


data.update(info)


print(data)
print("Age:", age)

x = 5
print(x)
