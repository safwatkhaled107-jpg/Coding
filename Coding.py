import time

numbers=input("Enter several numbers separated by spaces:\n").split()

values=[]

for num in numbers:

    values.append(int(num))

time.sleep(1),print("The list of the inserted numbers is:",values)

positive=0

negative=0

zeros=0

for num in values:

    if num > 0:

        positive+=1

    elif num < 0:    
        
        negative+=1

    else:
        
        zeros+=1

time.sleep(1),print("Positive numbers are repeated ",positive,"times")

time.sleep(1),print("Negative numbers are repeated ",negative,"times")

time.sleep(1),print("Zero numbers are repeated ",zeros,"times")