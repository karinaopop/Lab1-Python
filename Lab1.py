my_int = 42
my_float = 3.14
my_str = "Привіт, світ!"
my_bool = True

print("Ціле число:", my_int)
print("Дробове число:", my_float)
print("Рядок:", my_str)
print("Логічне значення:", my_bool)

a = int(input("Введіть ціле число a: "))
b = float(input("Введіть дробове число b: "))

sum_result = a + b
sub_result = a - b
mul_result = a * b
div_result = a / b

print(f"{a} + {b} = {sum_result}")
print(f"{a} - {b} = {sub_result}")
print(f"{a} * {b} = {mul_result}")
print(f"{a} / {b} = {div_result}")