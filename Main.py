# Week 1 Internship
# Improved Python Interaction Program

def get_name():
    while True:
        name = input("What is your name? ").strip()
        if name != "":
            return name
        else:
            print("Name cannot be empty. Please try again.\n")

def get_age():
    while True:
        age = input("How old are you? ").strip()
        if age.isdigit():
            return age
        else:
            print("Please enter a valid number for age.\n")

def get_hobby():
    while True:
        hobby = input("What is your favorite hobby? ").strip()
        if hobby != "":
            return hobby
        else:
            print("Hobby cannot be empty. Please try again.\n")

def main():
    print(" Welcome to My Data Science Internship Project \n")

    name = get_name()
    age = get_age()
    hobby = get_hobby()

    print("\n----------------------------------\n")

    print(f" Welcome {name}! ")
    print(f"You are {age} years old.")
    print(f"You love {hobby}.")

    print(f"Your name is {name} and you are {age} and you love {hobby}.")
    print("\nKeep learning and keep growing ")
    print("Thank you for trying my program ")

if __name__ == "__main__":
    main()
    