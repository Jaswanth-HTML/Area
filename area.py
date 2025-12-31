print("""Please a choose a choice from
    1. Area of rectangle.
    2. Area of triangle.
    3. Area of circle.
    4. Area of parallelogram""")

choice = int(input("Enter choice (1/2/3/4):- "))

if choice == 1:
    l = int(input("Enter length:- "))
    b = int(input("Enter breadth:- "))
    result = l * b
    print(f"Area is {result}")
elif choice == 2:
    h = int(input("Enter height:- "))
    b = int(input("Enter base:- "))
    result = h * b / 2
    print(f"Area is {result}")
elif choice == 3:
    r = int(input("Enter radius of circle:- "))
    result = 3.14 * r * r
    print(f"Area is {result}")
elif choice == 4:
    h = int(input("Enter height:- "))
    cb = int(input("Enter corosonding base:- "))
    result = h * cb
    print(f"Area is {result}")
else:
    print("Sorry :(. invalid input.")