
N = int(input("Donner un nombre positif : "))

S = 0

for i in range(1, N):
    if N % i == 0:
        S = S + i

if N > 1 and S == N:
    print("Nombre parfait")
else:
    print("Nombre non parfait")



