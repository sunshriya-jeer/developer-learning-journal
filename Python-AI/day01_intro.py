# Exercise 1: Create a Python program that prints your name, age, college, and what you are learning.
name="Sunshriya"
age=19
college="NMIET"
learning="python with AI"
print("My name is", name, "and I am", age, "years" 
" old. I study at", college, "and I am learning", learning  )
#Exercise 2: Create a Python program that prints the data type of the following variables: marks, percentage, subject, is_passed.
marks=85
percentage=85.5
subject="Python"
is_passed=True
print(type(marks),",", type(percentage),",", type(subject),",", type(is_passed))
#Exercise 3:
a="25"
b=10
c=12.5
d=1
a = int(a)
b = float(b)
c = str(c)
d = bool(d)
print(type(a))
print(type(b))
print(type(c))
print(type(d))
#Exercise 4:
name=input("Enter your name:")
age =int( input("Enter your age:"))
print("welcome",name)
print("your age is",age)
#Excercise 5:
name=input("Enter your name:")
age=int(input("Enter your age:"))
print("welcome",name)
print("your age is",age)
new_age=age+5
print("your age after 5 years:",new_age)
#Exercise 6:
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
print("Sum:", a+b) 
print("Difference:", a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Modulus:",a%b)
print("Floor Division:", a//b)
#Exercise 7:
age=int(input("Enter your age:"))
print(age>=18 )
id=input("Do you have an ID card? (yes/no):")
print(age>=18 and id.lower()=="yes")
#Exercise 8:
marks=int(input("Enter your marks:"))
if marks>=90:
    print("Excellent")
elif marks>=75:
    print("Very Good")
elif marks>=60:
    print("Good")
elif marks>=40:
    print("pass")
else:
    print("fail")
    #Exercise 9:
    for i in range(1,11):
        print(i)
#Exercise 10:
for i in range(2,21,2):
    print(i)
    #Exercise 11:
    num=int(input("Enter a number:"))
    for i in range(1,11):
        print(num,"x",i,"=",num*i)
        #Exercise 12:
        i=1
        while i<=10:
            print(i)
            i+=1
            #Exercise 13:
            for i in range(1,11):
                if i==5:
                    continue
                print(i)
#Exercise 14:
name=input("Enter your name:")
name_1= name.strip()
name_2=name_1.upper()
print(len(name_2))
print(name_2)
#Exercise 15:
name=input("Enter your name:")
age=int(input("Enter your age:"))
college=input("Enter your college name:")
print("hello!",name)
print("you are",age,"years old")
print("you study at",college)
new_age=age+5
print("your age after 5 years:",new_age)
#Exercise 16:
num=int(input("Enter a number:"))
if num%2==0:
    print(num,"is even")
else:
    print(num,"is odd")
#Exercise 17:
num=int(input("Enter a number:"))
if num>0:
    print(num,"is positive")
elif num<0:
        print(num,"is negative")
else:
        print(num,"is zero")
#Exercise 18:
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if num1>num2:
    print(num1,"is greater than",num2)
elif num1<num2:
    print(num1,"is less than",num2)
else:
    print(num1,"is equal to",num2)
#Exercise 19:
num=int(input("Enter a number:"))
for i inn range(1,11):
    print(num,"x",i,"=",num*i)