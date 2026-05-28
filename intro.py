count = 1
while count <= 5:
    print(count)
    count +=1
    

user_input = ""


while user_input.lower() != "quit":
    user_input = input("Enter a command (type 'quit' to exit): ")
    
    if user_input.lower() != "quit":
        print(f"You entered: {user_input}")

print("Loop terminated successfully.")