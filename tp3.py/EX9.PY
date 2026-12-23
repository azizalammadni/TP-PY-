
ch = input("Donner une chaine : ")

ch = ch.lower()
ch = ch.replace(" ", "")

inv = ""

for c in ch:
    inv = c + inv

if ch == inv:
    print("Palindrome")
else:
    print("Non palindrome")
