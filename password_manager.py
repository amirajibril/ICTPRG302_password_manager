# ICTPRG302 Assessment 2 - Password Manager
# Student Name: Amira Jibril
# Student ID: s8109031

# Global constant for the storage file name
FILENAME = "passwords.txt"

# Character set for ROT3 encryption/decryption
CHAR_SET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz`~!@#$%^&*()_-=|\\}]{[\"':;?/>.<, "

def rot3_encrypt(clear_text):
    """Encrypts the given text using ROT3 cipher."""
    encrypted_text = ""
    for char in clear_text:
        if char in CHAR_SET:
            index = CHAR_SET.find(char)
            new_index = (index + 3) % 94
            encrypted_text += CHAR_SET[new_index]
        else:
            # If character not in set, leave it as is (e.g., newline)
            encrypted_text += char
    return encrypted_text

def rot3_decrypt(encrypted_text):
    """Decrypts the given text using ROT3 cipher."""
    clear_text = ""
    for char in encrypted_text:
        if char in CHAR_SET:
            index = CHAR_SET.find(char)
            new_index = (index - 3) % 94
            clear_text += CHAR_SET[new_index]
        else:
            clear_text += char
    return clear_text

def add_credentials():
    """Gets user input, encrypts it, and saves it to the file."""
    print("\n--- Add New Credentials ---")
    url = input("Enter the URL/Resource: ")
    username = input("Enter the Username: ")
    password = input("Enter the Password: ")

    # Encrypt each piece of data
    encrypted_url = rot3_encrypt(url)
    encrypted_username = rot3_encrypt(username)
    encrypted_password = rot3_encrypt(password)

    # Combine with a delimiter
    combined_data = f"{encrypted_url}|||{encrypted_username}|||{encrypted_password}\n"

    # Open file in append mode (creates it if it doesn't exist)
    with open(FILENAME, 'a') as file:
        file.write(combined_data)

    print("Credentials added successfully!\n")

def search_credentials():
    """Searches for credentials by URL or username and displays the match."""
    print("\n--- Search Credentials ---")
    print("How would you like to search?")
    print("[1] By URL")
    print("[2] By Username")
    
    search_choice = input("Enter your choice (1 or 2): ")
    
    if search_choice not in ['1', '2']:
        print("Invalid choice. Returning to main menu.\n")
        return
    
    search_term = input("Enter your search term: ").lower()
    
    try:
        with open(FILENAME, 'r') as file:
            lines = file.readlines()
            
        found = False
        for line in lines:
            parts = line.strip().split('|||')
            if len(parts) == 3:
                encrypted_url, encrypted_username, encrypted_password = parts
                
                # Decrypt for comparison
                url = rot3_decrypt(encrypted_url)
                username = rot3_decrypt(encrypted_username)
                
                # Search based on user's choice
                if (search_choice == '1' and search_term in url.lower()) or \
                   (search_choice == '2' and search_term in username.lower()):
                    
                    # Decrypt password for display
                    password = rot3_decrypt(encrypted_password)
                    
                    print("\n--- Matching Credential Found ---")
                    print(f"URL: {url}")
                    print(f"Username: {username}")
                    print(f"Password: {password}")
                    print("------------------------------------\n")
                    
                    found = True
                    # Remove break if you want to find all matches
                    break  
        
        if not found:
            print("\nNo credentials found matching your search.\n")
            
    except FileNotFoundError:
        print("\nNo credentials stored yet (file not found).\n")

def main():
    """Main function to run the password manager program."""
    print("Welcome to the DigiCore Password Manager")

    choice = ''
    while choice != 'q':
        # Display menu
        print("\nPlease choose an option:")
        print("[1] Add new credentials")
        print("[2] Search credentials")
        print("[q] Quit")

        choice = input("\nEnter your choice: ").lower()

        # Respond to user's choice
        if choice == '1':
            add_credentials()
        elif choice == '2':
            search_credentials()
        elif choice == 'q':
            print("\nThank you for using the Password Manager. Goodbye!")
        else:
            print("\nInvalid option. Please choose 1, 2, or q.\n")


# Run the main function
if __name__ == "__main__":
    main()
    

