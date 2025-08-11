#name is the variable; this creates a container that holds this input
# = this is the assignment operator; we are assigning from right 
#       to left whatever the return value of the function 
#       on the right is
#input is the argument & it expects text only (a string)
#print is a function
# + is used as a concatenation operator
# can override the auto new line when you use print in sequence; 
#       use end="" to achieve this (end="")
#       sep=""
# parameters are what you CAN put into a function; 
#       arguments are what you ACTUALLY pass into a function
# positional parameters (order dictates order)
# named parameters are something like end and sep
# \ character is an escape character ("hello, \"friend\"")
# f string - format string in a special way; example below
# how to clean up the string when user kinda sucks at entering stuff

name = input("What's your name? ")

# remove whitespace from str
# function in this context is a "method"
name = name.strip()

# Capitalize user's name (only the first letter)
name = name.capitalize()

# capitalized the first letter of each word
name = name.title()

# Let's chain these
name = name.strip().title()

# All cleaned up
name = input("What's your name? ").strip().title()

# Split user's name into first name and last name
first, last = name.split(" ")

print ("Hello,",name)
print (f"Hello, {first}")



