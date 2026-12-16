num_people = int(input("¿Cuantas personas? "))
people = []
for x in range(num_people):
    person = int(input(f"Persona {x+1}:\n\tEdad: "))
    people.append(person)

old = 0
young = 0
total_age = 0
super_old = 0
for person in people:
    if person > 17:
        old += 1
    else:
        young += 1

    total_age += person

    if person > super_old:
        super_old = person

print(f"""
Resultados
menores: {young}
mayores: {old}
edad media: {total_age / num_people}
mayor edad: {super_old}
""")