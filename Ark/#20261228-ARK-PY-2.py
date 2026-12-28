#20261228-ARK-PT-2
def InputEntries():
    for i in range(8):
        Entries[i] = input("plz enter you first word: ")

def CountLongEntries(MinLength):
    count = 0
    for i in range(8):
        if len(Entries[i]) >= MinLength:
            count +=1
    return count

def BestEntry(Entries):
    mostVowel = Entries[0]
    maxCount = 0
    Vowel = ["A" , "E" , "I" , "O" , "U"]
    for i in range(8):
        current = Entries[i]
        currentCount = 0
        for o in range(len(Entries[i])):
            letter = current[o]
            if letter in Vowel:
                currentCount += 1
        if currentCount > maxCount:
            maxCount = currentCount
            mostVowel = current
    return mostVowel

Entries = [""] * 8
InputEntries()
print(CountLongEntries(6))
print(BestEntry(Entries))