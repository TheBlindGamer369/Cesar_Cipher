"""
Caesar Cipher Program

This program implements a simple Caesar cipher for encrypting and decrypting messages.
It supports shifting alphabetic characters (both uppercase and lowercase) by a specified key and logs operations to a file.

Usage:
    Run the script and follow the prompts to encrypt, decrypt, or quit.
"""

# Open the log file in append mode to record encryption/decryption operations.
with open("log.txt", "a", encoding="utf-8") as my_file:

    # Main program loop for user interaction.
    while True:
        # Prompt the user to select the operation mode.
        mode = input(
            "select E for encrypt, D for decrypt, C for clear log, or Q for quit.").lower()
        # Exit the program if the user chooses to quit.
        if mode == "q":
            print("Good bye.")
            break

        # Handle clearing the log file.
        elif mode == "c":
            my_file.truncate(0)
            print("Log file cleared.")

        # Handle encryption or decryption mode.
        elif mode in ("e", "d"):
            # Get the message to be encrypted or decrypted from the user.
            message = input("enter your message.")

            # Prompt for and validate the encryption/decryption key.
            while True:
                # Attempt to convert the input to an integer.
                try:
                    key = int(input("Enter a key between 1 and 25."))
                    break
                # Handle invalid input by prompting again.
                except ValueError:
                    print("Invalid input. \n Please enter a whole number.")

            # Initialize a list to store the translated characters.
            translated_list = []
            # Calculate the shift amount based on mode (positive for encrypt, negative for decrypt).
            shift = key if mode == "e" else -key
            # Iterate through each character in the message.
            for symbol in message:
                # Check if the symbol is an alphabetic character that can be shifted.
                if symbol.isalpha():
                    # Shift the character within its case (lowercase or uppercase).
                    base = 'a' if symbol.islower() else 'A'
                    shifted = chr((ord(symbol) - ord(base) + shift) %
                                  26 + ord(base))
                    translated_list.append(shifted)
                # Leave non-alphabetic characters unchanged.
                else:
                    translated_list.append(symbol)

            # Combine the translated characters into a single string.
            translated = "".join(translated_list)
            # Determine the verb for the output message based on the mode.
            verb = "encrypted" if mode == "e" else "decrypted"
            # Display the translated message to the user.
            print(f"Your {verb} message is: {translated}")
            # Create a log entry with the operation details.
            log_entry = f"Mode: {verb.capitalize()} | Key: {key} | Result: {translated}"
            # Write the log entry to the file.
            my_file.write(log_entry + "\n")


        # Inform the user of an invalid mode selection.
        else:
            print("That is not a valid option. \n Please choose E, D, or Q.")
