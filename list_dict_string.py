
"""1.write a python program to take a sentence from the user and reverse each word individually."""

a = "This is a sample string"
l = a.split()
st = []
for i in l:
    st.append(i[::-1])

"""2.Write a python program to count the frequency of each charactor in a string."""

# str1=input('Enter a string:- ')
# freq={}
# for i in str1:
#     if i in freq:
#         freq[i]+=1
#     else:
#         freq[i]=1

# print(freq)

"""3.Write a python program to remove duplicate elements from a list."""

# list=[1,2,3,2,4,5,4,6,7,6,8,9,8,9]
# l=[]
# for i in list:
#     if i not in l:
#         l.append(i)
# print(l)


"""4.Write a python progam to find the second largest elements in a list."""

# list=[8,2,3,4,9,6,7,1,5]
# largest=0
# sec_largest=0

# for i in list:
#     if i>=largest:
#         sec_largest=largest
#         largest=i
#     elif i>sec_largest:
#         sec_largest=i

# print(f'Second largest is:-{sec_largest}')

"""5.Write a python program to merge two dictionaries into one."""

# #........1st approach..........
# dict1={'a':1,'b':2,'c':3}
# dict2={'d':4,'e':5,'f':6}

# merge={**dict1,**dict2}
# print(merge)

# merged=dict1 | dict2
# print(merged)

# #.............2nd approach.......
# print()
# dict1={'a':1,'b':2,'c':3}
# dict2={'c':3,'e':5,'f':6}

# merge={**dict1,**dict2}
# print(merge)

# merged=dict1 | dict2
# print(merged)

# #.......3rd approach............
# print()
# dict1={'a':1,'b':2,'c':3}
# dict2={'c':4,'e':5,'f':6}

# merge={**dict2,**dict1}
# print(merge)

# merged=dict1 | dict2
# print(merged)


"""6.Write a python program to find common elements between two lists."""

# list=[1,2,3,4,5]
# l=[4,5,6,7,8]
# a=[]
# for i in list:
#     for j in l:
#         if i==j:
#             a.append(i)

# print(a)

"""7.Write a python program to count occurrence of each word in a sentence using dictionary."""



"""8.Write a python program to sort a list without using the built in sort() function."""

# list=[1,2,5,6,8,9,3,4,7]
# for i in range(len(list)):
#     for j in range(i+1,len(list)):
#         if list[i]>list[j]:
#             list[i],list[j]=list[j],list[i]

# print(list)

"""9.Write a python program to create a dictionary usign two lists."""

# key=['name','age','city']
# value=['kuber',21,'bhopal']

# dictionary=dict(zip(key,value))
# print(dictionary)

"""10.write a python program to find the longest word in a sentence."""

# a = "This is a sample strings"
# b = a.split()
# longest = 0
# st = ""
# for i in b:
#     if len(i) > longest:
#         longest = len(i)
#         st = i
# print(longest)
# print(st)
