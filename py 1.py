import random
target =  random.randint(1,200)

while True:

    num = int(input("guess"))
    if (target== num):
        print("right guess")

    elif (target<num):
        print("your no is to  big")

    else:
        print("no is too short")

 

