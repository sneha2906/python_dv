# num=int(input("Enter a number:"))

# i=1

# while i<11:
#     print(num, "*", i ,"=",num*i)

#     i+=1

# num=int(input("Enter a number:"))

# sum=0

# while num>0:
#     digit=num%10
#     sum+=digit
#     num=num//10
# print("Sum of digits:", sum)



# import random

# jackpot=random.randint(1,50)

# guess=int(input("Guess a number"))
# counter=1

# while guess!=jackpot:
#     if guess<jackpot:
#         print("Too small")
#     else:
#         print("Too large")

#     guess=int(input("Guess again"))
#     counter+=1

# else:
#     print("correct guess")
#     print("attempts:",counter)


# name=str("Sneha")
# print(name)
# print(str("This is my name"))

# a="It is hot today"
# print(a)
# del(a)
# # print(a)

# #concatenation
# name="Sneha"
# surname="Malakar"
# fullname=name + " " + surname
# print(fullname)

# print(name*4)
# print("cute"*3)

# print("False" and "True")
# print("True" and "False")

# print("True" or "False")
# print("False" or "True")

# print(bool("False"))

# #spliting of strings
# #this returns a list
# a="Zyaada load nhi leneka"
# splitted=a.split()
# print(splitted)

# b="Zyaada-load-nhi-leneka"
# c= b.split("-",2)
# print(c)
# print(b.split("-"))

# print(c[2].split("e")) #['nhi-l', 'n', 'ka']

# #positive indexing
# name="AkashGanga"
# print(len(name))
# print(name[9])
# print(name[5])

# #negative indexing
# print(name[-2])
# print(name[-1])

# #slicing
# sliced=name[5::-1]
# print(sliced)
# print(name)

# #reverse 
# reversed= name[::-1]
# print(reversed)

# s="hello world"
# print(s[-1:-6:-1])

# #Editing
# x="holalala"
# x[0]="H"
# print(x) #error coz stirngs are immutable

# print("A" >"B") #false coz 65<66
# print("Hi" < "hello")
# print("H"<"h")
# print("" or "hello")#hello
# print("" and "hello") #empty

name="Sneha"
print(name.lower())
print("S".lower() in "Sneha") #False
print(max("Sneha"))
print(min("SnEha"))
ts="I wanna see daylight"
print(ts.title())
print(ts.upper())
print("I only see daylight".upper())
print("oonly fools rush in".count("o"))
print("oonly fools rush in".find("O"))
print("oonly fools rush in".find("r"))

print('my name is Sneha'.index('m'))
# print('my name is Sneha'.index('z')) # gives error
print('my name is Sneha'.index('m',1))
print('my name is Sneha'.endswith('sneha'.capitalize()))
print('my name is Sneha'.startswith('yayy'))

print("yayy-bro".isidentifier())
print("yayy".isidentifier())

words=['hi,','i am','Sneha']
print(" ".join(words))
print("".join(words))
print("-".join(["2025", "09", "23"]))

print("  Sneha  Malakar   ".strip())

print("hi, i am Sneha, human".replace('human','cute'))