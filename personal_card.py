# Personal Information Card

print("="*50)
print("         Personal Information card".center(50))
print("="*50)

# Get inputs
first_name = input("Enter First Name: ")
last_name = input("Enter Last name: ")
age = input("Enter Age: ")
gender = input("Enter Gender: ")
dob = input("Enter Date of Birth: ")
email = input("Enter Email Address: ")
phone_number = input("Enter Phone number: ")
city = input("Enter City: ")
province = input("Enter Province: ")
country = input("Enter Country: ")
favourite_colour = input("Enter Favourite Colour: ")
favourite_food = input("Enter Favourite food: ")
dream_career = input("Enter Dream Career: ")
favourite_language = input("Enter Favourite Language: ")
favourite_movie = input("Enter Favourite Movie: ")
favourite_sport = input("Enter Favourite Sport: ")

# Print formatted card
print("\nPersonal Details")
print("-"*50)
print(f"{'First Name':<15} : {first_name}")
print(f"{'Last name':<15} : {last_name}")
print(f"{'Age':<15} : {age}")
print(f"{'Gender':<15} : {gender}")
print(f"{'Date of Birth':<15} : {dob}")

print("\nContact Information")
print("-"*50)
print(f"{'Email Address':<15} : {email}")
print(f"{'Phone number':<15} : {phone_number}")

print("\nLocation")
print("-"*50)
print(f"{'City':<15} : {city}")
print(f"{'Province':<15} : {province}")
print(f"{'Country':<15} : {country}")

print("\nPersonal Interests") 
print("-"*50)
print(f"{'Favourite Colour':<15} : {favourite_colour}")
print(f"{'Favourite food':<15} : {favourite_food}")
print(f"{'Dream Career':<15} : {dream_career}")
print(f"{'Favourite Language':<15} : {favourite_language}")
print(f"{'Favourite Movie':<15} : {favourite_movie}")
print(f"{'Favourite Sport':<15} : {favourite_sport}")

print("\n" + "="*50)
print("Thank you for completing your Personal Information Card!")
print("Have a wonderful day and keep practising Python!")
print("="*50)

# Bonus: Summary option
summary = input("\nDo you want a summary detail of you card(y/n)")
if summary.lower() == 'y':
    print(f"\nHello {first_name} {last_name}!")
    print(f"You are a {age}-year-old aspiring {dream_career} from {city},")
    print(f"{province}, {country}.")
    print(f"Your favourite food is {favourite_food} and you love {favourite_sport}.")