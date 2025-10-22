# Write a program to check the rightmost set of your  number

def Rightmost(n):
    if n == 0:
        return 0

    Pos = 1

    while (n&1) == 0:
        n = n >> 1
        Pos += 1
    return Pos

n = int(input("Input number : "))
pos = Rightmost(n)

if pos > 0:
    print("Rightmost Number is: ", n)
    print("Rightmost Number is at: ", pos)
else:
    print("Number has no bitsa")