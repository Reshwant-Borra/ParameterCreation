import random

file = open("QuadratStrOn1.txt", "r")
file2 = open("QuadratEndothelialOn.txt", "r")

numbers = []
numbers1 = []

for i in file:
    numbers = i.split(",")
for i in file2:
    numbers1 = i.split(",")
Fibro = []
Endo = []
for x in numbers:
    Fibro.append(x.strip())
for x in numbers1:
    Endo.append(x.strip())


FibroClean = []

for i in range(0, len(Fibro), 2):
    found = False

    for x in range(0, len(Endo), 2):
        if Fibro[i] == Endo[x] and Fibro[i+1] == Endo[x+1]:
            found = True
            break

    if found == False:
        FibroClean.append(Fibro[i])
        FibroClean.append(Fibro[i+1])
FibroNoDuplicate = []
for i in range(100):
    x = random.randrange(0, len(FibroClean), 2)
    xCord = FibroClean[x]
    yCord = FibroClean[x+1]
    FibroClean.pop(x+1)
    FibroClean.pop(x)
    FibroNoDuplicate.append(xCord)
    FibroNoDuplicate.append(yCord)

print(FibroNoDuplicate)

file3 = open("QuadratStrOn.txt", "w")
for num in FibroNoDuplicate:
    file3.write(f"{num}, ")
