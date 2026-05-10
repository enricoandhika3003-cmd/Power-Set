#PowerSet
import math

def PowSet(set, SetSize):
    
    PowerSetSize = (int)(math.pow(2, SetSize))
    outer = 0
    inner = 0
    
    for outer in range(0, PowerSetSize):
        for inner in range(0, SetSize):
            if((outer&(1 << inner)) > 0):
                print(set[inner], end = "")
        print("")

size = int(input("Enter array size: "))

set = []
for i in range(0, size):
    n = int(input("Enter element: "))
    set.append(n)

print(PowSet(set, len(set)))

#FlipBits
def totalFlip(num1, num2):
    
    flips = 0
    while(num1 > 0 or num2 > 0):
        t1 = (num1 & 1)
        t2 = (num2 & 1)
        if(t1 != t2):
            flips += 1
        
        num1 >>= 1
        num2 >>= 1
    
    return flips

number1 = int(input("Enter First number: "))
number2 = int(input("Enter Second number: "))

print(("\nNumber of flips needed: "), totalFlip(number1, number2))

#AllSubString
def allss(s):
    substrings = []

    for i in range(len(s)):
        for j in range(i+1, len(s)+1):
            substrings.append(s[i : j])
    
    print("\n")
    for sub in substrings:
        print(sub)

stng = str(input("Enter string: "))
allss(stng)