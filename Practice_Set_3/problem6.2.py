# Take a user input string and check if it is a palindrome (same forwards and backwards)


string = input(str("Please Enter the Word:""\n")) 

lowerstring = string.lower()

if lowerstring == lowerstring[::-1]:
        print(f"{string} is a palindrome")

else:
        print(f"{string} is not a palindrome")
