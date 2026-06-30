# Get the current year
current_year = datetime.now().year

# Ask the user for information
recipient_name = input("Enter the recipient's name: ")
year_of_birth = int(input("Enter the recipient's year of birth: "))
personalized_message = input("Enter a personalized birthday message: ")
sender_name = input("Enter the sender's name: ")

# Calculate the recipient's age
age = current_year - year_of_birth

# Display the birthday card
print("\n" + "*" * 35)
print(f"Happy Birthday, {recipient_name}!")
print(f"{recipient_name}, let's celebrate your {age} years of awesomeness!")
print(f"Wishing you a day filled with joy and laughter as you turn {age}!\n")
print(personalized_message)
print("\nWith love and best wishes,")
print(sender_name)
print("*" * 35)