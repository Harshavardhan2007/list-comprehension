#list compression
#a=["python","codegnan","course"]
#["PYTHON',"CODEGNAN","COURSE"]
#syntax
#a=[expr for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''
#a=["vja","hyd","vzg"]
#["VJA","HYD","VZG"]
'''b=[i.upper() for i in a]
print(b)'''
'''b=["PYTHON","JAVA","DSA"]
c=[i.lower() for i in b]
print(c)'''
'''a=[2,3,4,5,6,8,12,13]
b=[i*i for i in a]
print(b)'''
# if usage in list comprehension
#print 0 to 15
#print( even number in range (21))
#task 1
'''b=[print(i) for i in range(0,16)]'''
'''b=[i for i in range(0,16)]
print(b)'''
#task2
'''b=[i for i in range(21) if i%2==0]
print(b)
b=[i**2 for i in range(21) if i%2==0]
print(b)'''
#task 3
'''fruits=["apple","banana","grapes","mango","brerry"]
a=[i for i in fruits if "a" in i]
print(a)'''
#a=[print(i) for i in fruits if "a" not in i]
#no elif usage in list compression
#if -else usage in list comprehension
'''b=[i*i  if i%2==0 else i*5 for i in range(0,31)]
print(b)'''
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(0,len(a))]
print(c)'''
#real time application
# real time application

account = int(input("account: "))

card = input("insert the card: ")
username = input()

if card.upper() == "C":
    print(f"welcome {username}")

    password = int(input("enter pin: "))

    if password == 1234:
        print("1.withdraw 2.Balance enquiry")

        option = int(input())

        if option == 1:
            amount = int(input("enter the amount withdraw: "))

            account = account - amount

            print("balance in your account", account)

        else:
            print("Balance enquiry", account)

    else:
        print("incorrect password")

else:
    print("invalid card")





