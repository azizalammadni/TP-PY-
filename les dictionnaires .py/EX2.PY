equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}
print(equipements)
print(equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print(code, etat)
print(len(equipements))
compteur = 0
for etat in equipements.values():
    if etat == "Fonctionnel":
        compteur += 1

print(compteur)