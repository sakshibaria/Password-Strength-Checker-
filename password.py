import re

def check_password_strength(password):
    score = 0  # Initialize the score to 0
    
    # Check if the length is at least 8 characters
    if len(password) >= 8:
        score += 1  # Add 1 point if the password is 8 or more characters long
    else:
        return "Weak Password: Length must be at least 8 characters"  # If the password is too short, return a message immediately
    
    # Check for uppercase, lowercase, numbers, and special characters
    if re.search(r'[A-Z]', password):  # Regex to check if there is an uppercase letter
        score += 1
    if re.search(r'[a-z]', password):  # Regex to check if there is a lowercase letter
        score += 1
    if re.search(r'[0-9]', password):  # Regex to check if there is a number
        score += 1
    if re.search(r'[\W_]', password):  # Regex to check if there is a special character (anything other than alphanumeric)
        score += 1

    # Check for common patterns (e.g., "12345", "password")
    common_patterns = ['12345', 'password', 'qwerty', 'abc123'"111111", 
    "abcdef", 
    "letmein", 
    "welcome", 
    "monkey", 
    "iloveyou", 
    "firstname123", 
    "birthday", 
    "petname123", 
    "qwertyuiop", 
    "asdfghjkl", 
    "zxcvbnm", 
    "qwerty123", 
    "password1", 
    "12345abc", 
    "letmein123", 
    "welcome1", 
    "superman", 
    "dragon", 
    "football", 
    "starwars"]
    for pattern in common_patterns:  # Loop through each pattern
        if pattern in password.lower():  # If any of the patterns appear in the password
            score -= 2  # Subtract 2 points for common patterns
    
    # Determine password strength based on score
    if score < 4:
        return "Weak Password: Consider using a mix of characters, digits, and symbols."
    elif 4 <= score < 5:
        return "Moderate Password: Good, but you can make it stronger."
    else:
        return "Strong Password: Great choice!"

# Test the function
password = input("Enter your password: ")  # Ask for user input
print(check_password_strength(password))  # Check the password and print the result
