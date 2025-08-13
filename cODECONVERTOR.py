import string
# making dictionary for Morse code and NATO
# 01. making Morse Code Dictionary
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', 
    '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....', 
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----', 
    ' ': '/'}

# 02. all NATO phonetic alphabet
NATO = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'}

# functions to encode
# 01. creating a function to convert user input text to Morse Code
def to_morse(text):
    result = ""
    for char in text.upper():
        result += MORSE_CODE.get(char, '?') + " "
    return result.strip()

# 02. making function for Caesar Cipher (it shifts letters by 3 positions aplhabetically)
def to_caesar(text, shift=3):
    result = ""
    for char in text:
        if char.isalpha():
            base = 'A' if char.isupper() else 'a'
            shifted = chr((ord(char) - ord(base) + shift) % 26 + ord(base))
            result += shifted
        else:
            result += char
    return result

# 03. creating a function for ROT13 (same as Caesar but with a shift 13)
def to_rot13(text):
    return to_caesar(text, 13)

# 04. creating function to convert text to Binary
def to_binary(text):
    return ' '.join(format(ord(char), '08b') for char in text)

# 05. creating function to convert text to Hexadecimal
def to_hex(text):
    return ' '.join(format(ord(char), '02x') for char in text)

# 06. creating function to convert text to NATO Phonetic Alphabet
def to_nato(text):
    result = ""
    for char in text.upper():
        result += NATO.get(char, char) + " "
    return result.strip()

# 07. making function to reverse the text
def to_backwards(text):
    return text[::-1]

# Main program for user input
def main():
    print("Welcome to the Text to Code Convertor!")
    print("Choose an option to encode your text:")
    print("1. Morse Code")
    print("2. Caesar Cipher")
    print("3. ROT13")
    print("4. Binary")
    print("5. Hexadecimal")
    print("6. NATO Phonetic")
    print("7. Backwards")

    choice = input("Enter the number of your choice: ")
    text = input("Enter the text you want to encode: ")

    if choice == '1':
        print("Encoded in Morse Code:", to_morse(text))
    elif choice == '2':
        print("Encoded in Caesar Cipher:", to_caesar(text))
    elif choice == '3':
        print("Encoded in ROT13:", to_rot13(text))
    elif choice == '4':
        print("Encoded in Binary:", to_binary(text))
    elif choice == '5':
        print("Encoded in Hexadecimal:", to_hex(text))
    elif choice == '6':
        print("Encoded in NATO Phonetic Alphabet:", to_nato(text))
    elif choice == '7':
        print("Backwards Text:", to_backwards(text))
    else:
        print("Sorry, that's not a valid choice. Choose from the given options.")
    print("decoded text: ",text)
    print("THANK YOU.")

# calling the function
main()
