# positive indexing

# a ="hello" #string
# print(a[0])
# print(a[1])
# print(a[2])

# negative indexing

# a ="hello"
# print(a[4],a[-1])

#string slicing

# str ="SHERYIANS"
# print(str[0:4:1])


# str ="sheryians"
# print(str[::]) #for complete sclicing                            

# str ="hello how are you" #space are also considered 
# print(str[6:9])

# str ="hello how are you"
# print(str[14:])

# print(ord("A")) #To find unnicode use these

# c = input("give me a charracter :-")
# value    print("Capital letter")
#=ord(c)
# if value >= 65 and value <= 90:
#   elif value >=97 and value <= 122:
#     print("small letter")
# else:
#     print("special charachter")

# tanisq bhaiya questions

#count the number of digits in a number
# def count(n):
#     count =0
#     while n>0:
#         digit =n%10
#         count+=1
#         n =n//10
#     print(f"count of digit is {count}")

# count(45498561456)

#if you are using return fuction alwasys use print in function

#if we use return inside a function it will act like a mini variable and untill  unless we didn't print the variable the output will not be displayed 

# Find the sum of digits of a number (e.g - 123 = 6)
# def check_sum(n:int):
#     sum =0
#     while n> 0:
#         digit = n % 10 
#         sum = sum + digit
#         n = n //10
#     return  (f"sum is {sum}")

# print(check_sum(4857))

#check wheather a numbewr is armstrong or not for just 3 digits
# def armstrong(n):
#     sum = 0
#     copy = n
#     while n > 0:
#         digit = n % 10
#         power = digit ** 3
#         sum = sum + power
#         n = n // 10
#     if copy == sum :
#         print("armstrong number")
#     else:
#         print("not a armstrong number ")
# armstrong(121)