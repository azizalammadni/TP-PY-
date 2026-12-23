rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print(rapport)
print(len(rapport))
print(rapport.count("ECG"))
print("Normal" in rapport)
nouveau = rapport.replace("Normal", "À vérifier")
print(nouveau)
lignes = rapport.splitlines()
print(lignes)