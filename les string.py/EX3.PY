phrase = input("Donner une phrase : ")
print(phrase.upper())
print(phrase.lower())
print(len(phrase))
mots = phrase.split()
print(len(mots))
voyelles = "aeiouyAEIOUY"
compteur = 0

for lettre in phrase:
    if lettre in voyelles:
        compteur += 1

print(compteur)
for mot in mots:
    print(mot)
plus_long = max(mots, key=len)
print(plus_long)