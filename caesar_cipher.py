# caesar_cipher.py
# A simple Caesar Cipher tool that encrypts and decrypts text.
# The Caesar Cipher works by shifting each letter in the text by a fixed number of positions.
# For example, with a shift of 3: A -> D, B -> E, Z -> C (wraps around)


def caesar_cipher(text, shift, mode='encrypt'):
    """Encrypt or decrypt a string using the Caesar Cipher algorithm."""

    result = []

    # Decryption is just encryption in reverse — negate the shift
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            # Figure out whether we're working in uppercase or lowercase
            # ord('A') = 65, ord('a') = 97 — we use this as our zero-point
            base = ord('A') if char.isupper() else ord('a')

            # Shift the character, then wrap around with % 26 so it stays in the alphabet
            # Example: 'Y' (index 24) + shift 3 = 27 % 26 = 1 = 'B'
            shifted_index = (ord(char) - base + shift) % 26
            result.append(chr(base + shifted_index))
        else:
            # Spaces, numbers, punctuation — leave them as-is
            result.append(char)

    return ''.join(result)


def get_mode():
    """Ask the user whether they want to encrypt or decrypt."""
    while True:
        mode = input("What would you like to do? (E)ncrypt or (D)ecrypt: ").strip().lower()
        if mode in ('e', 'encrypt'):
            return 'encrypt'
        elif mode in ('d', 'decrypt'):
            return 'decrypt'
        else:
            print("  Hmm, didn't catch that. Type 'E' to encrypt or 'D' to decrypt.\n")


def get_shift():
    """Ask the user for a shift value and validate it."""
    while True:
        try:
            shift = int(input("Enter a shift value (1 to 25): "))
            if 1 <= shift <= 25:
                return shift
            else:
                print("  The shift needs to be between 1 and 25. Give it another go.\n")
        except ValueError:
            print("  That doesn't look like a number. Please enter a whole number between 1 and 25.\n")


def main():
    print("\nWelcome to the Caesar Cipher Tool!")
    print("This program can encrypt or decrypt any text using a shift of your choice.")
    print("-" * 55)

    while True:
        print()

        mode  = get_mode()
        text  = input("Enter your text: ")
        shift = get_shift()

        output = caesar_cipher(text, shift, mode)

        print()
        print("Here's your result:")
        print(f"  Original  : {text}")
        print(f"  {mode.capitalize()}ed : {output}")
        print(f"  (Shift used: {shift})")

        print()
        again = input("Want to go again? (Y/N): ").strip().lower()
        if again != 'y':
            print("\nThanks for using the Caesar Cipher Tool. See you!")
            break


if __name__ == "__main__":
    main()
