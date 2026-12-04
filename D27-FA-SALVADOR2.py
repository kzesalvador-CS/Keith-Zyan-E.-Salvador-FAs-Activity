
print("Student Information Formatter")

first = input("Enter first name: ")
last = input("Enter last name: ")
birthday = input("Enter birthday: ")
subject = input("Enter favorite subject: ")

name = first + " " + last

print("\nStudent Information")
print("Name:", name.title())
print("Name Code:", name.upper())
print("Birthday:", birthday.upper())
print("Favorite Subject:", subject.title())
print("Character Count:", len(name))
