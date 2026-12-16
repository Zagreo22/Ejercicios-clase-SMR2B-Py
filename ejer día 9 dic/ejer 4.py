frase = input("Introduce una frase: ")
cont = 0
for letra in frase:
    if letra in "aeiou":
        cont += 1
print(f"La frase tiene {cont} vocales.")