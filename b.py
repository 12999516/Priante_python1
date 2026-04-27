import random as rand

num = rand.randrange(1, 10)

numg = int(input("dimmi il numero che secondo te è da indovinare tra 1 e 10 "))

if num == numg:
    print("hai indovinato")
elif num > numg:
    print("hai guessato un numero minore")
elif num < numg:
    print("hai guessato un numero maggiore")
else :
    print("non dovrebbe succedere")