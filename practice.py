# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print('*'*i)
#     i=i-1

# n=int(input("enter any number"))
# i=1

# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+'*'*i)
#     i=i-1

# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+' *'*i)
#     i=i+1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+' *'*i)
#     i=i-1


# year=int(input("enter any number"))
# if(year%4==0 and year%100 !=0) or (year%400==0 and year%100==0):
#     print('leepyear')

# else:
#     print("not a leep year")


# x=int(input("enter any number"))
# y=int(input("enter any number"))

# max_no=max(x,y)
# while True:
#     if (max_no%x==0 and max_no%y==0):
#         break
#     max_no=max_no+1
#     print(max_no)

# x=int(input("enter any number"))
# fact=1
# i=1
# while i<=x:
#     fact=fact*i
#     print(fact)
#     i=i+1

# x=int(input("enter first number"))
# y=int(input("enter second number"))

# tmp=x
# x=y
# y=tmp
# print('first number is',x)
# print('second number is',y)

# x=input("enter any string")
# y=input("enter any string")

# str1=sorted(x)
# str2=sorted(y)

# if str1==str2:
#     print("anagram ")

# else:
#     print("not anagram")   


# import random
# def psw():
#     psw1=int(input("enter psw digit number"))
#     character='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYA1234567890'
#     return''.join(random.choice(character) for i in range(psw1))
# print(psw())

# start=int(input("enter any number"))
# end=int(input("enter any number"))

# for num in range(start,end+1):
#     print(f"\nTable:{num}")
#     for i in range(1,11):
#         print(f"{num}X{i}={num*i}")

# single keliye 
# start=int(input("enter any number"))
# for i in range(1,11):
#     print(start*i)


# print natural number horizontal

# n=int(input("enter any number"))
# for i in range(1,n+1):
#     print(i,end=",")

# sum
# n=int(input("Enter any number"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

# sum of start or end 
# start=int(input("enter any number"))
# end=int(input("enter any number"))

# sum=0
# for i in range(start,end+1):
#     sum=sum+i
#     print("numbers of",start,"and end",end,"total =",sum)

