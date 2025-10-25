num=int(input("enter a number"))
count=8


while num>0:
    num=num//10
    count=count+1

print("number of digits", count)