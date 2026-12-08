# Life Number
date = input("Enter your birthday (YYYYMMDD or YYYYDDMM, 8 digits): ")
if len(date) != 8 or not date.isdigit():
    print("Invalid date format!")
else:
    # Repeat while there is more than one digit
    while len(date) > 1:
        total = 0
        # Add all the digits
        for digit in date:
            total += int(digit)
        # Store the result as a string
        date = str(total)
    print("Your Life Number is: " + date)
