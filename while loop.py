""" #  Basic while loop

i=1
while i<=6:
    i+=1 # i=i+1
    print(i)


# in this code was not stop until we press stop like Ctrl+C


is_failed=True
i=1 #attempt
while is_failed:
    print(f"Try{i}")
    i+=1


 
is_failed=True
i=1 #attempt
while is_failed:
    if i%2!=0: # is not even number
        i=i+1
        continue
    print(f"Attempt{i}")
    i+=1
    if i>100:
        break
"""

i=0
while i<=10:
    x=0
    while x<i:
        print("chandana",end=" - ")
x=x+1
i=i+1
    
