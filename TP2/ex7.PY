age1=int(input("taper votre age: "))
nom1=input("taper votre nom:")
age2=int(input("taper votre age: "))
nom2=input("taper votre nom:")
age3=int(input("taper votre age: "))
nom3=input("taper votre nom:")
if age1>age2 and age1>age3:
    print("la personne le plus agè est",nom1)
elif age2>age1 and age2>age3:
    print("la personne le plus agè est",nom2)
else:
    print("la personne le plus agè est",nom3)
