# Caesar Cipher

A simple Python script that implements the Caesar cipher for encrypting and decrypting messages using a shift key, preserving the case of alphabetic characters. It also provides an option to clear the operation log.

## Features

- **Encryption**: Shift alphabetic characters forward by a specified key (1-25).
- **Decryption**: Shift alphabetic characters backward by a specified key.
- **Log Management**: Clear the log file of all previous entries.
- **Logging**: Automatically logs each encryption/decryption operation to `log.txt`.
- **Input Validation**: Ensures the key is a valid integer between 1 and 25.
- **Case Preservation**: Preserves the case of alphabetic characters (uppercase remains uppercase, lowercase remains lowercase).

## Requirements

- Python 3.13


## Usage

1. Clone or download the repository.
2. Run the script from the command line:

   ```
   python cesar_cyfer.py
   ```

3. Follow the on-screen prompts:
   - Select **E** for encrypt, **D** for decrypt, **C** for clear log, or **Q** for quit.
   - If encrypting/decrypting, enter your message and a key (1-25).
   - Non-alphabetic characters (e.g., spaces, punctuation) remain unchanged.

## Example

### Encryption
- Input: `Hello World!` with key `3`
- Output: `Khoor Zruog!`

### Decryption
- Input: `Khoor Zruog!` with key `3`
- Output: `Hello World!`

### Clearing Log
- Select `C` to empty `log.txt`.

## Files

- `cesar_cyfer.py`: The main script.
- `log.txt`: Log file for recording operations (created automatically).

## Notes

- The cipher only shifts lowercase alphabetic characters (a-z).
- Operations are logged in the format: `Mode: Encrypted | Key: 3 | Result: khoor`
- The script runs in an infinite loop until you choose to quit.

## License

This project is open-source. Feel free to use and modify as needed.