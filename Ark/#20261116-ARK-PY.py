#20261116-ARK-PY

valid = False
ivalid = False

Rainfall = []

while valid == False :
    for i in range(1, 26) :
        r = float(int(input("please enter your", (i + 1), "th days' record: ")) * 10 / 10)
        while ivalid == False:
            if 0.0 <= r and r <= 120.0 :
                ivalid = True

