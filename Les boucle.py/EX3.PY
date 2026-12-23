ch = input("Donner une chaine : ")

result = ""
i = 0

while i < len(ch):
    compteur = 1

    while i + 1 < len(ch) and ch[i] == ch[i + 1]:
        compteur = compteur + 1
        i = i + 1

    result = result + ch[i] + str(compteur)
    i = i + 1

print(result)