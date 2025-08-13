a=int(input("enter first number"))
b=int(input("enter second number"))

print("\--- Arithmetic Operators---")
print(f"Addition : {a} + {b} = {a+b}")
print(f"Subtraction : {a} - {b} = {a-b}")
print(f"Multiplication : {a} * {b} = {a*b}")
print(f"Division : {a} / {b} = {a/b}")
print(f"Floor Division : {a} // {b} = {a//b}")
print(f"Modulus : {a} % {b} = {a%b}")
print(f"Exponents : {a} ** {b} = {a**b}")

print("\n--- Assignment Operators---")

c=a
print(f"Initial value of c : {c}")

c += b
print(f"c += b -> {c}")

c -= b
print(f"c -= b -> {c}")

c *= b
print(f"c *= b -> {c}")

c /= b
print(f"c /= b -> {c}")