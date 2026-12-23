from mediatheque import retards

limite = int(input("Entier : "))
nombre_adherents = 0
for empreinte in retards:
    if retards[empreinte] < limite:
        nombre_adherents = nombre_adherents + 1
print(nombre_adherents)