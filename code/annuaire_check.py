from mediatheque import retards
from annuaire import annuaire
from fonctions import sha256_hex, statut

for email in annuaire:
    empreinte = sha256_hex(email)
    if empreinte in retards:
        print(email, ":", statut(retards[empreinte]))