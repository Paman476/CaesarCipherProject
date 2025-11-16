# caesar_cipher.py
def _shift_char(c: str, shift: int) -> str:
    """Shift a single character preserving case. Non-letters returned unchanged."""
    if 'A' <= c <= 'Z':
        # ord('A') == 65
        base = ord('A')
        # Map to 0-25, add shift, mod 26, map back
        return chr((ord(c) - base + shift) % 26 + base)
    if 'a' <= c <= 'z':
        base = ord('a')
        return chr((ord(c) - base + shift) % 26 + base)
    # Non-letter characters are unchanged
    return c

def encrypt_caesar(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher with given shift (positive int)."""
    shift = shift % 26
    return ''.join(_shift_char(c, shift) for c in text)

def decrypt_caesar(text: str, shift: int) -> str:
    """Decrypt text encrypted with Caesar cipher with given shift."""
    # Decryption is encryption with negative shift
    shift = (-shift) % 26
    return ''.join(_shift_char(c, shift) for c in text)

def interactive_cli():
    print("Simple Caesar Cipher (Python)")
    while True:
        mode = input("\nChoose mode - (E)ncrypt, (D)ecrypt, (Q)uit: ").strip().lower()
        if mode == 'q' or mode == 'quit':
            print("Goodbye!")
            break
        if mode not in ('e', 'encrypt', 'd', 'decrypt'):
            print("Please type E, D, or Q.")
            continue

        text = input("Enter your message: ")
        # Validate shift input
        raw_shift = input("Enter shift value (integer, can be negative): ").strip()
        try:
            shift = int(raw_shift)
        except ValueError:
            print("Shift must be an integer. Try again.")
            continue

        if mode.startswith('e'):
            result = encrypt_caesar(text, shift)
            print("\nEncrypted message:")
            print(result)
        else:
            result = decrypt_caesar(text, shift)
            print("\nDecrypted message:")
            print(result)

if __name__ == "__main__":
    interactive_cli()
