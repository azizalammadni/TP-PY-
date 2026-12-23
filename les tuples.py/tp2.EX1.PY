patient = ["P001", "Ahmed", 25, 1.75, 70.5]
print("1.",patient)
print("2. l'identifiant du patient :",patient[0])
print("3. le nom du patient :",patient[1])
print("4. son âge :",patient[2])
print("5. sa taille et son poids ",patient[3],"et",patient[4])
print("6. le nombre d'éléments du tuple :",len(patient))
x="Ahmed" in patient
print(" le nom Ahmed existe dans le tuple :",x)
patient[2]=30
print(patient[2])#Errore