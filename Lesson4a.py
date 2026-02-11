# Nested if

age=20
weight=50

if age >=18:
    if weight >=50:
        print("You can donate")

    else:
        print("you can't donate")
    
else:
    print("You are underage")


has_id=True
is_student=True

if is_student:
    if has_id:
        print("You can enter the school")
    
    else:
        print("You don't have an ID")

else:
    print("You are not a student")