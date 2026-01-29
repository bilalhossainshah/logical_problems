ex = "2+3+7"
num = "0123456789"
opr =  "+-*/"

res = 0
c_opr = None

    
for char in ex:
    if char in num:
        char = int(char)

        if c_opr is None:
            res = char
        elif c_opr == "+":
            res = res + char
        elif c_opr == "-":
            res = res - char
        elif c_opr == "*":
            res = res * char
        elif c_opr == "/":
            res = res / char

    elif char in opr:
        c_opr = char
print(res)