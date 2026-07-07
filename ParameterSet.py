import random
import csv

file = open ("noShufflePS.csv", "w")
file.write("divProbP,dieProbP,divProbN,dieProbN,activProbPN,activProbNP,activProbF,divProbFP,activProbM,activProbE,Dataset\n")
file1 = open ("ShufflePS.csv", "w")
file1.write("divProbP,dieProbP,divProbN,dieProbN,activProbPN,activProbNP,activProbF,divProbFP,activProbM,activProbE,Dataset\n")

divProbPArray = []
dieProbPArray = []
divProbNArray = []
dieProbNArray = []
activProbPNArray = []
activProbNPArray = []
activProbFArray = []
divProbFPArray = []
activProbMArray = []
activProbEArray = []

divProbPStart = 0.02
dieProbPStart = 0.005
divProbNStart = 0.01
dieProbNStart = 0.005
activProbPNStart = 0.015
activProbNPStart = 0.002
activProbFStart = 0.001
divProbFPStart = 0.01
activProbMStart = 0.005
activProbEStart = 0.005

for i in range(10000):

    divProbPInterval = divProbPStart + ((0.18 - 0.02) / 9999) * i
    dieProbPInterval = dieProbPStart + ((0.06 - 0.005) / 9999) * i
    divProbNInterval = divProbNStart + ((0.12 - 0.01) / 9999) * i
    dieProbNInterval = dieProbNStart + ((0.05 - 0.005) / 9999) * i
    activProbPNInterval = activProbPNStart + ((0.08 - 0.015) / 9999) * i
    activProbNPInterval = activProbNPStart + ((0.025 - 0.002) / 9999) * i
    activProbFInterval = activProbFStart + ((0.05 - 0.001) / 9999) * i
    divProbFPInterval = divProbFPStart + ((0.15 - 0.01) / 9999) * i
    activProbMInterval = activProbMStart + ((0.08 - 0.005) / 9999) * i
    activProbEInterval = activProbEStart + ((0.08 - 0.005) / 9999) * i
    dataset = i + 1

    divProbPArray.append(divProbPInterval)
    dieProbPArray.append(dieProbPInterval)
    divProbNArray.append(divProbNInterval)
    dieProbNArray.append(dieProbNInterval)
    activProbPNArray.append(activProbPNInterval)
    activProbNPArray.append(activProbNPInterval)
    activProbFArray.append(activProbFInterval)
    divProbFPArray.append(divProbFPInterval)
    activProbMArray.append(activProbMInterval)
    activProbEArray.append(activProbEInterval)
    file.write(f"{divProbPInterval},{dieProbPInterval},{divProbNInterval},{dieProbNInterval},{activProbPNInterval},{activProbNPInterval},{activProbFInterval},{divProbFPInterval},{activProbMInterval},{activProbEInterval},{dataset}\n")

    
for i in range(10000):
    dataset1 = i + 1
    divProbPSelection = random.randint(0, 9999)
    dieProbPSelection = random.randint(0, 9999)
    divProbNSelection = random.randint(0, 9999)
    dieProbNSelection = random.randint(0, 9999)
    activProbPNSelection = random.randint(0, 9999)
    activProbNPSelection = random.randint(0, 9999)
    activProbFSelection = random.randint(0, 9999)
    divProbFPSelection = random.randint(0, 9999)
    activProbMSelection = random.randint(0, 9999)
    activProbESelection = random.randint(0, 9999)
    while divProbPArray[divProbPSelection] <= divProbNArray[divProbNSelection]:
        divProbNSelection = random.randint(0, 9999)

    file1.write(f"{divProbPArray[divProbPSelection]},{dieProbPArray[dieProbPSelection]},{divProbNArray[divProbNSelection]},{dieProbNArray[dieProbNSelection]},{activProbPNArray[activProbPNSelection]},{activProbNPArray[activProbNPSelection]},{activProbFArray[activProbFSelection]},{divProbFPArray[divProbFPSelection]},{activProbMArray[activProbMSelection]},{activProbEArray[activProbESelection]},{dataset1}\n")


file.close()
file1.close()