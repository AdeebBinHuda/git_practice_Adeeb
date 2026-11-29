
import datetime

print("My name is adeeb")
x = datetime.datetime.now()
print(f"Today is : {x}")


from utils import add, subtract, multiply, divide

try:
    a = 10
    b = 0

    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", divide(a, b))

except ValueError as e:
    print("Error:", e)