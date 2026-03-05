števila = int(input("Vnesite samo eno število: "))

for i in range(1,števila +1):
    for n in range(števila - i):
        print(" ",end=" ")
    for x in range(i):
        print("*",end=" ")
    print()
