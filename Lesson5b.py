# Functions with 

def greet(name):
    print("Hi",name)
    print("Good Morning",name)
    print("Hi",name,"Welcome to Modcom")

greet("Chris")
greet("Lewis")

def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)

add(num1=30,num2=20)
add(num1=30,num2=70)
add(num1=50,num2=70)


def subtract(num1,num2):
    difference=num1-num2
    print("The difference is",difference)

subtract(num1=30,num2=20)
subtract(num1=70,num2=30)

def multiply(num1,num2):
    product=num1*num2
    print("The product is",product)

multiply(num1=10,num2=20)
multiply(num1=5,num2=6)

def divide(num1,num2):
    division=num1/num2
    print("The division is",division)

divide(num1=42,num2=7)

def modulus(num1,num2):
    modulus=num1%num2
    print("The modulus is",modulus)

modulus(num1=15,num2=4)

def floor_div(num1,num2):
    floor_div=num1//num2
    print("The floor division is",floor_div)

floor_div(num1=15,num2=4)

def simple_interest(principle,rate,years):
    interest =principle*rate*years/100
    print("The simple interest is",interest)

simple_interest(principle=1000,rate=10,years=2)

def triangle_area(base,height):
    triangle_area=base*height/2
    print("The area of the triangle is",triangle_area)

triangle_area(base=10,height=4)

def square_area(width,height):
    square_area=width*height
    print("The area of the square is",square_area)

square_area(width=5,height=5)

def circle_area(radius):
    circle_area=22/7*radius**2
    print("The area of the circle is",circle_area)

circle_area(radius=7)

def BMI(mass,height):
    BMI=mass/height**2
    print("The body mass index is",BMI)

BMI(mass=70,height=1)