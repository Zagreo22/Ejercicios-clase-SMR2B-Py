n = int(input("Dime un número: "))

"""
resultado = 0
for i in range(n):
    resultado = i + resultado
print(resultado)
"""

resultado = 0
for i in range(n):
    if i % 2 != 0:
        resultado = i + resultado

print(resultado)
