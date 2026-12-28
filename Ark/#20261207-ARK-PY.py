#20261207-ARK-PY
array = [""] * 20

bcount = 0
count = 0
maxcount = 0

for i in range(20):
    while True:
        arraay = input(f"plz enter the status of the {i + 1}th seat, F for free, B for booked: ")
        if arraay == "F" or arraay == "B":
            break
        else:
            print("invalid input, try again!")
    array[i] = arraay
    if arraay == "B":
        bcount += 1
    if array[i] == "F":
        count += 1
    elif array[i] == "B":
        count = 0
    if maxcount < count:
        maxcount = count

print("there are " , bcount , "seats are booked")
print("the longest run of consecutive free seats is " , maxcount)

if maxcount >= 4:
    print("yes")
else:
    print("no")