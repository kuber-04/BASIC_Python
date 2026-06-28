
"""......IF ELSE......"""


"""1.Ask the user to enter a number and check if it is positive."""

# num=int(input("Enter a number :- "))
# if num>=0:
#     print("Number is positive")

"""2.Ask the user to enter a number and check it is negative."""

# num=int(input("Enter a number:- "))
# if num<0:
#     print("Number is negative")
# else:
#     print("Please! enter negative number")

"""3.Ask the user to enter a number and check if it is even or add."""

# num=int(input("Enter a number:- "))
# if num%2==0:
#     print("Even number")

# else:
#     print("Odd number")

"""4.Ask the user to enter a number and check if it is greater than 10."""

# num=int(input("Enter a number:- "))
# if num>10:
#     print("greater than 10")

# else:
#     print("10 se bada number dalo")

"""5.Ask the user to enter a number and check if it is equal to 0."""

# num=int(input("Enter a number:- "))
# if num==0:
#     print("Number is equal to zero")

# else:
#     print("only put zero")

"""6.Ask the user to enter two numbers and print the greater number."""

# print("Enter two numbers ")
# a,b=int(input()),int(input())
# if a>b:
#     print(f'{a} is greater than {b}')

# else:
#     print(f'{b} is greater than {a}')

"""7.Ask the user to enter two numbers and print the smaller number."""

# print("Enter two numbers")
# a,b=int(input()),int(input())
# if a<b:
#     print(f'{a} is smaller than {b}')

# else:
#     print(f'{b} is smaller than {a}')

"""8.Ask the user to enter their age and check if they are eligible to vote."""

# age=int(input("Enter your age:- "))
# if age>=18:
#     print('YOu are eligible for vote')

# else:
#     print("You are not eligible for vote")

"""9.Ask the user to enter a number and check if it is divisible by 5."""

# num=int(input("Enter a number:- "))
# if num%5==0:
#     print("divisible by 5")

# else:
#     print("not divisible by 5")

"""10.Ask the user to enter a number and check if it is divisible by 2 and 3."""

# num=int(input("Enter a number:- "))
# if num%2==0 and num%3==0:
#     print('divisible by 2 and 3')

# else:
#     print('not divisible by 2 and 3')

"""11.Ask the user to enter marks and check pass or fail(pass if>=40)"""

# num=int(input("Enter a marks number:- "))
# if num>=40:
#     print("pass")

# else:
#     print('fail')

"""12.Ask the user to enter a number and check if it is between 1 and 100."""

# num=int(input("Enter a number:- "))
# if num>1 and num<100:
#     print('it is between 1 and 100')

# else:
#     print("it is not between 1 and 100")

"""13.Ask the user to enter temperature and check if it is hot(>30) or cold."""

# temp=int(input("Enter a temperature :- "))
# if temp>30:
#     print(" hot temperature")

# else:
#     print("cold temperature")

"""14.Ask the user to enter a number and check if it is multiple of 10."""

# num=int(input("Enter a number:- "))
# if num%10==0:
#     print('Multiple of 10')

# else:
#     print('not multiple of 10')

"""15.Ask the user to enter a number and check if it is less than 0,equal to 0,or greater than 0."""

# num=int(input("Enter a number:- "))
# if num==0:
#     print("Number is equla to 0")

# elif num<0:
#     print('Number is less than 0')

# else:
#     print('number is greater than 0')



"""......CONTROLSTATEMEMT......"""



"""1.Ask the user to enter a number and check if it is even or odd."""

# num=int(input("Enter a number:- "))
# if num%2==0:
#     print('even number')

# else:
#     print('odd number')

"""2.Ask the user to enter a number and check if it is positive , negative or zero."""

# num=int(input("Enter a number:- "))
# if num>0:
#     print('number is positive')

# elif num<0:
#     print('number is negative')

# else:
#     print('number is zero')

"""3.Ask the user to enter two numbers and print the greater number."""

# print("Enter two numbers")
# a,b=int(input()),int(input())
# if a>b:
#     print(f'{a} is greater than {b}')

# else:
#     print(f'{b} is greater than {a}')

"""4.Ask the user to enter a number and print numbers from 1 to that number using loop."""

# num=int(input("Enter a number:- "))
# for i in range(1,num+1):
#     print(i,end=' ')

"""5.Ask the user to enter a number and print its multiplication table."""

# num=int(input("Which table you want to print :- "))
# for i in range(1,11):
#     print(f'{num}*{i}={num*i}')

"""6.Ask the user to enter a number and print sum from 1 to n."""

# num=int(input("Enter a number:- "))
# sum=0
# for i in range(1,num+1):
#     sum+=i

# print("sum from 1 to n :-",sum)

"""7.Ask the user to enter a number and check if it is divisible by 2 and 3."""

# num=int(input("Enter a number:- "))
# if num%2==0 and num%3==0:
#     print('divisible by 2 and 3')

# else:
#     print('not divisible by 2 and 3')

"""8.ask the user to enter a number and count digits using loop."""

# num=int(input("Enter a number:- "))
# count=0
# while num!=0:
#     digit=num%10
#     count+=1
#     num//=10

# print("digit is ",count)

"""9.Ask the user to enter a number and print reverse of number."""

# num=int(input("Enter a number:- "))
# reverse=0
# while num!=0:
#     reverse=reverse*10+num%10
#     num//=10

# print('Reverse number is :-',reverse)

"""10.Ask the user to keep taking input until user enters 0 and print total sum."""

# sum=0
# while True:
#     num=int(input("Enter a number:- "))
#     sum+=num

#     if num==0:
#         print('total sum is :- ',sum)



"""......CONDITIONAL OPERATOR......"""



"""1.Ask the user to enter a number and print 'even' or 'odd' using conditional operator."""

# num=int(input("Enter a number:- "))
# if num%2==0:
#     print('even number')

# else:
#     print('odd number')

"""2.Ask the user to enter a number and print 'positive' or 'negative'."""

# num=int(input("Enter a number:- "))
# if num>0:
#     print('number is positive')

# else:
#     print('number is negative')

"""3.Ask the user to enter two numbers and print the greater number."""

# print("Enter two numbers")
# a,b=int(input()),int(input())
# if a>b:
#     print(f'{a} is greater than {b}')

# else:
#     print(f'{b} is greater than {a}')

"""4.Ask the user to enter tow numbers and print the smaller number."""

# print("Enter two numbers")
# a,b=int(input()),int(input())
# if a<b:
#     print(f'{a} is smaller than {b}')

# else:
#     print(f'{b} is smaller than {a}')

"""5.Ask the user to enter a number and check if it is zero or not."""

# num=int(input("Enter a number:- "))
# if num==0:
#     print("Number is zero")

# else:
#     print("number is not zero")

"""6.Ask the user to enter age and print 'eligible' or 'not eligible' (voting>=18)."""

# age=int(input("Enter your age:- "))
# if age>=18:
#     print('YOu are eligible for vote')

# else:
#     print("You are not eligible for vote")

"""7.Ask the user to enter marks and print 'pass' or 'fail' (pass>=40)."""

# num=int(input("Enter a marks number:- "))
# if num>=40:
#     print("pass")

# else:
#     print('fail')

"""8.Ask the user to enter a number and print 'greater than 10' or 'less or equal to 10'."""

# num=int(input("Enter a number:- "))
# if num>10:
#     print("number is greater than 10")

# elif num<10:
#     print("number is less than 10")

# else:
#     print("Number is equal to 10")

"""9.Ask the user to enter a number and print 'divisible by 5' or 'not divisible'."""

# num=int(input("Enter a number:- "))
# if num%5==0:
#     print('Divisible by 5')

# else:
#     print('not divisible by 5')

"""10.Ask the user to enter two numbers and check if they are equal or not."""

# print("Enter two numbers")
# a,b=int(input()),int(input())
# if a==b:
#     print(f'{a} and {b} are equal.')

# else:
#     print(f'{a} and {b} are not equal.')


"""11.Accept a year and check if it a leap year or not ."""

# year=int(input('Enter a year and check leap year:- '))
# if (year%100 !=0 or year%4 ==0) and (year%100 !=0 or year%400==0):
#     print("Leap year")

# else:
#     print("Not a leap year")

"""12.Accept the gender from the user as char and print the respective greeting message."""

# gender=input('Enter your gender like (m or M) and (f or F) :- ')
# if gender in 'mM':
#     print("Good morning sir!..")

# elif gender in 'fF':
#     print('Good morning mam')

# else:
#     print('Wrong input')

"""13.Accept name and age from the user.check if the user is a valid voter or not.Print after how many years the user will be eligible."""

# name=input("Enter your name:- ")
# age=int(input("Enter your age:- "))

# if age>=18:
#     print(f' hello {name} , you are valid voter')

# else:
#     print(f'sorry {name} , you can not cast the vote')
#     print(f'you are eligible after "{18-age}" year')

"""14.Accept an english alphabet from user and check if it is consonent or a vowel."""

# alpha=input('Enter a alphabet and check vowel and consonent:- ')
# if alpha in 'aeiouAEIOU':
#     print('..vowel..')

# else:
#     print('...consonent...')

