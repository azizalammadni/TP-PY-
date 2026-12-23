
N = int(input("Donner un nombre positif : "))

temp = N
S = 0

while temp > 0:
    chiffre = temp % 10

    F = 1
    for i in range(1, chiffre + 1):
        F = F * i

    S = S + F
    temp = temp // 10

if N > 0 and S == N:
    print("Strong Number")
else:
    print("Not Strong Number")
