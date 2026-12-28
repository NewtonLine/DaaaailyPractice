# 20261228-ARK-PY
def HasDigit(password):
    count = 0
    for i in range(len(password)):
        current = password[i]
        if current in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            count +=1
    if count != 0:
        return True
    else:
        return False

def IsStrong(password):
    digits = 0
    for i in range(len(password)):
        digits += 1
    if digits >= 8 and HasDigit(password) == True:
        return True
    else:
        return False

valid = False

while not valid:
    password = input("plz enter your password: ")
    if IsStrong(password) == True:
        print("Accepted")
        valid = True
    else:
        print("Weak, try again!")