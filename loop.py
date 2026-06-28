"""1.Ask the user to enter a number and print all prime numbers up to that number."""

# num=int(input('enter a number:- '))

# for i in range(2,num+1):
#     count=0
    
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1

#     if count==2:
#         print(i)


"""2.Ask the user to enter a number and check if it is Armstrong number."""

# num=int(input('Enter a number:- '))
# copy=num
# arms=0
# length=len(str(num))
# while num!=0:
#     arms=arms + (num%10)**length
#     num//=10

# if copy==arms:
#     print("Your number is armstrong number")

# else:
#     print("your number is not armstrong number")


"""3.Ask the user to enter a number and print the sum of digits using loop."""

# num=int(input('enter a number:- '))
# sum=0
# while num!=0:
#     sum=sum+(num%10)
#     num//=10

# print(f'sum of digit is - {sum}')

"""4.Ask the user to enter a number and print reverse of the number."""

# num=int(input('enter a number:- '))
# rev=0
# while num!=0:
#     rev=rev*10+(num%10)
#     num//=10

# print(f'reverse number is - {rev}')

"""5.Ask the user to enter a number and check if it is palindrome."""

# num=int(input('enter a number:- '))
# copy=num
# palin=0
# while num!=0:
#     palin=palin*10 + (num%10)
#     num//=10

# if copy==palin:
#     print("YOur number is palindrome number")

# else:
#     print("YOur number is not a palindrome number")

"""6.Ask the user to enter a number and print all numbers between 1 to n that are divisible by both 3 and 5."""

# num=int(input('enter a number:- '))
# found=False
# for i in range(1,num+1):
#     if i%3==0 and i%5==0:
#         print(i)
#         found=True

# if  not found:
#     print('Not divisible by 3 and 5')



"""7.Ask the user to enter a number and print factorial using loop without using built in functions."""

# num=int(input('enter a number:- '))
# fact=1

# for i in range(1,num+1):
#     fact=fact*i

# print('factorial is -',fact)

"""8.Print all the factors of a number."""

# num=int(input("Enter a number and find factors.:- "))
# for i in range(1,num+1):
#     if num%i==0:
#         print(i)

"""9.print the sum of all factors of a number."""

# num=int(input("Enter a number and find factors.:- "))
# sum=0
# for i in range(1,num+1):
#     if num%i==0:
#         sum+=i

# print('sum of all factors are - ',sum)

"""10.Accept a number and check if it a perfect number or not."""

# num=int(input("Enter a number and check perfect number:- "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum+=i

# if num==sum:
#     print("perfect number")

# else:
#     print("not a perfect number")

"""11.seprate each digit of a number and print it on the new line."""

# num=int(input("Enter a number:- "))

# while num!=0:
#     print(num%10)
#     num//=10

"""12.Accept a number and print its reverse."""

# num=int(input('Enter a number:- '))
# rev=0

# while num!=0:
#     rev=rev*10 + (num%10)
#     num//=10

# print('Reverse number is - ',rev)

"""13.Accept a number and check if it is a pallindromic number."""

num=int(input('Enter a number:- '))
copy=num
pallin=0

if num<0:
    print('not a pallindromic number')

while num!=0:
    pallin=pallin*10 + (num%10)
    num//=10

if copy==pallin:
    print('Pallindromic number')

else:
    print('not a pallindromic number')

"""14.Check if the number is prime or not."""

# num=int(input('Enter a number and check prime or not:- '))

# if num<=1:
#     print('Not Prime')

# else:
#     for i in range(2,num):
#         if num%i==0:
#             print('Not Prime')
#             break
#     else:
#         print('Prime')



"""BASIC LOOP"""


"""1.Print numbers from 1 to 5 using a for loop."""

# num=5
# for i in range(1,num+1):
#     print(i)

"""2.Print numbers from 1 to 10."""

# for i in range(1,11):
#     print(i)

"""3.Print even numbers from 1 to 10."""

# even=10
# for i in range(2,even+1,2):
#     print(i)

"""4.Print odd numbers from 1 to 10."""

# odd=10
# for i in range(1,odd+1,2):
#     print(i)

"""5.Print numbers from 10 to 1 (reverse order)."""

# for i in range(10,0,-1):
#     print(i)

"""6.Print multiplication table of 2."""

# for i in range(2,21,2):
#     print(i)


"""Medium level"""


"""1.Ask the user to enter a number and print sum of first n natural numbers."""

# num=int(input('Enter a number:- '))
# sum=0
# for i in range(1,num+1):
#     sum+=i

# print(f'Sum of first n natural numbers are:- {sum}')

"""2.Ask the user to eter a number and print factorial of that number."""

# num=int(input('Enter a number:- '))
# fact=1
# for i in range(1,num+1):
#     fact*=i

# print("Factorial are:-",fact)

"""3.Ask the user to enter a number and print all even numbers up to that number."""

# num=int(input('Enter a number:- '))
# for i in range(1,num+1):
#     if i%2==0:
#         print(i)

"""4.Ask the user to enter a number and print all odd numbers up to that number."""

# num=int(input('Enter a number:- '))
# for i in range(1,num+1):
#     if i%2!=0:
#         print(i)

"""5.Ask the user to enter a number and print numbers divisible by 5 up to that number."""

# num=int(input('Enter a number:- '))
# for i in range(1,num+1):
#     if i%5==0:
#         print(i)

"""6.Ask the user to enter a number and print the product of numbers from 1 to n."""

# num=int(input('Enter a number:- '))
# product=1
# for i in range(1,num+1):
#     product*=i

# print("products are:-",product)

"""7.Ask the user to enter a number and print the sum of even numbers up to that number."""

# num=int(input('Enter a number:- '))
# sum=0
# for i in range(1,num+1):
#     if i%2==0:
#         sum+=i

# print(f'Sum of even numbers are:- {sum}')

"""8.Ask the user to enter a number and print squares of numbers from 1 to n."""

# num=int(input('Enter a number:- '))
# for i in range(1,num+1):
#     print(f'{i}^2={i**2}')

"""9.Ask the user to enter a number and print sum of odd numbers up to n."""

# num=int(input('Enter a number:- '))
# sum=0
# for i in range(1,num+1):
#     if i%2!=0:
#         sum+=i

# print(f'Sum of odd numbers are:- {sum}')

"""10.Ask the user to enter a number and print reverse of that number using loop."""

# num=int(input('Enter a number:- '))
# for i in range(num,0,-1):
#     print(i)

"""11.Take a digit input from user and reverse it using for loop."""

# n=int(input('Enter your digit:- '))
# digit=""
# for i in str(n)[::-1]:
#     digit=digit+i

# print(digit)

"""12.Print the largest digit in a number."""

# n=4289
# largest=0
# for i in str(n):
#     a=int(i)
#     if a>largest:
#         largest=a

# print('Largest digit is :-',largest)

"""13.Keep taking input until user enters 0,then print sum."""

# sum=0
# while True:
#     n=int(input('Enter your number:- '))

#     if n==0:
#         break
#     sum+=n

# print(sum)

"""14.Count number of digits using while loop."""

# num=int(input('Enter a number and count digit:- '))
# count=0
# while num!=0:
#     num%10
#     count+=1
#     num//=10

# print(f'Number of digits are :- {count}')

"""15.Take a number as input and print its table."""

# table=int(input('Which table you want to print:- '))
# for i in range(1,11):
#     print(f'{table}*{i}={i*table}')

