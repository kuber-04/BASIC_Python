
"""BASIC STRING"""

"""1.Ask the user to enter a string and print its first character."""

# str1=input('Enter a string:- ')
# print("First character is:-",str1[0])

"""2.Ask the user to enter a string and print its last character."""

# str1=input('Enter a string:- ')
# print("Last character is:-",str1[-1])

"""3.Ask the user to enter a string and print the second character."""

# str1=input('Enter a string:- ')
# print('Second character is:-',str1[1])

"""4.Ask the user to enter a string and print the first 3 characters using slicing."""

# str1=input('Enter a string:- ')
# print("First three characters are:-",str1[0:3])

"""5.Ask the user to enter a string and print the last 3 characters using slicing."""

# str1=input('Enter a string:- ')
# print("Last 3 characters are:-",str1[-1:-4:-1])

"""6.Ask the user to enter a string and print characters from index 1 to 4."""

# str1=input('Enter a string:- ')
# print(str1[1:5])

"""7.Ask the user to enter a string and print the string in reverse using slicing."""

# str1=input('Enter a string:- ')
# print(str1[::-1])

"""8.Ask the user to enter a string and print every second character."""

# str1=input('Enter a string:- ')
# print(str1[0:len(str1):2])

"""9.Ask the user to enter a string and print characters from index 2 to end."""

# str1=input('Enter a string:- ')
# print(str1[2:len(str1)])

"""10.Ask the user to enter a string and print characters from start to index 4."""

# str1=input('Enter a string:- ')
# print(str1[0:5])


"""HARD STRING"""


"""1.Print string in reverse, its length, in uppercase, lowercase and copy into another string ."""

# s=input('Enter a string:- ')
# print("Reverse:-",s[::-1])
# print('Length:-',len(s))
# print('Uppercase:-',s.upper())
# print('Lowercase:-',s.lower())


"""2.Arrange string characters such that lowercase letters should come first."""

# s=input('Enter a string:- ')
# lower=""
# upper=""

# for i in s:
#     if i.islower():
#         lower+=i

#     else:
#         upper+=i

# result=lower+upper
# print("Result:-",result)

"""3.Count all letters, digits, and special symbols from a given string
Given:- str1='P@#yn26at^&i5ve'
Expected outcome.
Total counts of chars, digits, and symbols
"""

# s='P@#yn26at^&i5ve'
# letter=0
# digit=0
# special=0

# for i in s:
#     if i.isalpha():
#         letter+=1

#     elif i.isdigit():
#         digit+=1

#     else:
#         special+=1

# print("Letters:-",letter)
# print("Digit:-",digit)
# print("Special symbols:-",special)

"""4.Compare two strings without using inbuilt functions."""

# s1=input('Enter a first string:- ')
# s2=input('Enter a second string:- ')
# if s1==s2:
#     print('String are equal..')

# else:
#     print('String are not equal..')

"""5.Count vowels from given string."""

#..........1st approach.....................

# s=input('Enter a string and count vowel:- ')
# count=0
# for i in s.lower():
#     if i in "aeiou":
#         count+=1

# print('Number of vowels:-',count)

#............2nd approach....................

# s=input('Enter a string and count vowel:- ')
# count=0
# for i in s:
#     if i in "aeiouAEIOU":
#         count+=1

# print("Number of vowels:-",count)

"""6.Reverse a string."""

# s=input('Enter a string:- ')
# rev=""
# for i in s:
#     rev=i+rev
    
# print('Reverse:-',rev)

"""7.Check string is Pallindrome or not."""

# s=input('Enter a string:- ')

# if s==s[::-1]:
#     print('Pallindrome')

# else:
#     print('Not pallindrome')

