#Q 1: Write a Python program to find all the numbers from 2000 to 3200 (both included) that are divisible by 7 but not a multiple of 5. The numbers obtained should be printed in a comma-separated sequence on a single line.

# result =[]
# for i in range(2000,3201):
#     if(i%7==0) and (i%5!=0):
#         result.append(str(i))

# print(",".join(result))

# l=[]
# for i in range(2000, 3201):
#     if (i%7==0) and (i%5!=0):
#         l.append(str(i))

# print (",".join(l))

#Q 2: Write a program which can compute the factorial of a given numbers.

# def fact(x):
#     if x == 0:
#         return 1
#     return x * fact(x - 1)
# x =int(input("Enter a number: "))
# print(fact(x))

#Q 3: Write a program which accepts a sequence of comma-separated numbers from console and generate a list and a tuple which contains every number.
n=int(input())
d=dict()
for i in range(1,n+1):
    d[i]=i*i
print(d)
