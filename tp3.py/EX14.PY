
ch = input("Donner une chaine : ")

res = ""

for c in ch:
    if c not in res:
        res = res + c

print(res)
