from mediatheque import retards
from fonctions import statut

statut_saisi = input("Statut : ")
if statut_saisi not in ['ok', 'relance', 'suspendu']:
    print("statut erroné")
else:
    nombre_adherents = 0
    for empreinte in retards:
        if statut(retards[empreinte]) == statut_saisi:
            nombre_adherents = nombre_adherents + 1
    print(nombre_adherents, "adhérent(s)", statut_saisi)