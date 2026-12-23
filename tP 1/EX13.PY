q=int(input("taper la quantite acheteè:"))
p=float(input("taper le prix unitaire "))
P=p*q
r=P*15/100
print("le prix total avant reduction est :" ,p)
print("le montant de reduction est :",r)
print("le prix final a payer :",P-r)