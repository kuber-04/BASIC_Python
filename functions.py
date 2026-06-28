
"""1.Write a function to check if a number is prime or not."""

# def prime(n):
#     if n<=1:
#         print('Not prime')
#     else:
#         for i in range(2,n):
#             if n%i==0:
#                 print('Not Prime')
#                 break
#         else:
#             print("Prime")

# num=int(input("Enter a number and check prime or not:- "))
# prime(num)

"""2.Write a function to return sum of all numbers from 1 to n."""

# def add(n):
#     sum=0
#     for i in range(1,n+1):
#         sum+=i
#     return sum

# num=int(input('Enter a number:- '))
# print('sum of all numbers are - ',add(num))


"""3.Write a function to count vowels in a string."""

# def count_vowel(s):
#     count=0
#     for i in s:
#         if i in 'aeiouAEIOU':
#             count+=1
#     return count

# str1=input('Enter a string and count vwoel:- ')
# print('count vowel is :- ',count_vowel(str1))

"""4.Write a function to print fibonacci series up to n terms."""

# def fibonacci(n):
#     a=0
#     b=1
#     for i in range(n):
#         print(a,end=' ')
#         a,b=b,a+b

# num=int(input('Enter a number to print fibonancci series :- '))
# fibonacci(num)

"""5.Write a function to find second largest element in a list."""

# def largest(l): 
#     largest=0
#     sec_largest=0
#     for i in l:
#         if i>=largest:
#             sec_largest=largest
#             largest=i
#         elif i > sec_largest:
#             sec_largest=i
#     return sec_largest

# list=[1,8,2,3,4,5,6,7,9]
# print("Second largest :-",largest(list))

"""6.Write a function to remove duplicate elements from a list."""

# def duplicate(l):
#     a=[]
#     for i in l:
#         if i not in a:
#             a.append(i)
#     return a

# list=[1,22,22,3,4,55,55,6,7,8,8,9]
# print(duplicate(list))


"""7.write a function to check whether a number is armstrong or not."""

# def armstrong(n):
#     copy=n
#     arms=0
#     length=len(str(n))
#     while n!=0:
#         arms=arms + (n%10)**length
#         n//=10

#     if arms==copy:
#         print("Armstrong number")

#     else:
#         print('Not a armstrong number')


# num=int(input('Enter a number and check armstrong number:- '))
# armstrong(num)



"""8.Write a function to count frequency of each character in a string."""

# def frequency(s):
#     freq={}
    
#     for i in s:
#         if i in freq:
#             freq[i]+=1
#         else:
#             freq[i]=1

#     return freq

# str1=input('Enter a string:- ')
# print(frequency(str1))

"""9.Write a function to find common elements between two lists."""

# def common(l,l1):
#     a=[]
#     for i in l:
#         for j in l1:
#             if i==j:
#                 a.append(i)
#     return a

# list=[1,2,3,4,5]
# list1=[4,5,6,7,8]
# print(common(list,list1))

"""10.Write a function to sort a  list without using built-in sort()."""

# def sort(l):
#     for i in range(len(l)):
#         for j in range(i+1,len(l)):
#             if l[i]>l[j]:
#                 l[i],l[j]=l[j],l[i]

#     return l

# list=[1,9,7,4,3,8]
# print(sort(list))


a=12
b=13
print(a+b)
