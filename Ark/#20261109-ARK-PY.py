#20261109-PY-ARKcd "F:\N4\Nathan!3l4tk!ns\ARK"
#1QP4
'''
Numbers = [12, 45, 23, 67, 34, 89]

sumnum = 0
minimum = Numbers[0]
count = 0

for i in range(len(Numbers)):
    num = Numbers[i]
    sumnum += num
    if Numbers[i] < minimum:
        minimum = Numbers[i - 1]
    if Numbers[i] > 40:
        count += 1


avernum = sumnum / len(Numbers)

print(sumnum , avernum , minimum , count)
'''
#M5E1
'''
num = int(input("enter your number of students: "))

score = [0] * num

for i in range(num):
    s = float(input(f"enter your {i + 1}th student's score: "))
    score[i] = s

print(score , score[0] , score[-1])
'''
#M5E2
'''
num = 8
count = 0

numlist = [0] * num

for i in range(num):
    n = int(input(f"enter your {i + 1}th number: "))
    numlist[i] = n
    if numlist[i] > 0:
        count += 1

print(count)
'''
#M5E3
'''
num = 6

numlist = [0] * num

minimum = numlist[num - 1]
maximum = numlist[0]

for i in range(num):
    n = int(input(f"enter your {i + 1}th number: "))
    numlist[i] = n
    if numlist[i] > maximum:
        maximum = numlist[i]
    if numlist[i] < minimum:
        minimum = numlist[i]

print(maximum , minimum) 
'''
#M5E4
'''
num = 5

namelist = [0] * num

for i in range(num):
    nameee = str(input(f"enter your {i + 1}th name: "))
    namelist[i] = nameee

namee = str(input("which name do you wnat to search in the namelist? \n"))

if namee in namelist:
    print("name found")
else:
    print("name not found")
'''