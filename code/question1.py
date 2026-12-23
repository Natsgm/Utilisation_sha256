jours = int(input("Jours de retard : "))
if jours == 0:
    print("ok")
elif jours <= 14:
    print("relance")
else:
    print("suspendu")