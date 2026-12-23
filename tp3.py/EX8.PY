
ch = input("Donner une chaine : ")
car = input("Donner un caractere : ")

C = 0

for c in ch:
    if c == car:
        C = C + 1

print("Frequence :", C)
