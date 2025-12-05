def q1():
    num = int(input("Enter your number"))
    print(num)
    

    if num%5 == 0:
        print("It is divisible by 5")

    else:
        print("Not divisible")
    

def q2():
    num2 = int(input("Enter your number"))
    print(num2)

    if num2%2 == 0:
        print("Your number is even")

    else:
        print("Your number is odd")



def q3():
    oddlist = [1, 3, 5, 7]
    evenlist = [2, 4, 6, 8]
    even = False

    num3 = int(input("Select your number"))

    if num3%2 == 0:
        print("Your number is even")
        even = True

    else:
        print("Your number is odd")
        even = False

    if even == False:
        oddlist.append(num3)
    else:
        evenlist.append(num3)

    oddlist.sort()
    evenlist.sort()
    print(oddlist)
    print(evenlist)
    
