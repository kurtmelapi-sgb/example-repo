# Initialize variables to keep track of the total sum and the number of entries
total_sum = 0
count = 0

# Start a while loop that runs indefinitely until broken
while True:
    #ask the use for input and convert it into a float
    user_input = float(input("Please enter a number(or -1 to stop): "))

    # Check if the user wants to stop
    if user_input == -1:
        break

    # Skip the number if it is 0, as per requirements
    if user_input == 0:
        print("0 is not a valid input. Please try again.")
        continue
    # Add valid input to total_sum and increment count
    total_sum += user_input
    count += 1

    # Calculate and display the average only if at least one valid number is entered
if count > 0:
    average = total_sum / count
    print(f"The average of the valid numbers entered is: {average}")
else:
    print("No valid numbers were entered to calculate an average.")