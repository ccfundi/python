# Logical operators

# marks=0
marks=float(input("Enter student marks: "))

if marks >=0 and marks <=20:
    print("Failed")

elif marks >=21 and marks <=40:
    print("Below Average")

elif marks >=41 and marks <=60:
    print("Above Average")

elif marks >=61 and marks <=100:
    print("Excellent")

else:
    print("Invalid marks")

