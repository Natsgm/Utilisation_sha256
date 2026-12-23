from mediatheque import emprunts
from fonctions import sha256_hex

empreinte = sha256_hex("maiwenn.le-goff@laposte.net")
if empreinte in emprunts:
    print("inscrite")
else:
    print("non inscrite")