# binary_decoder.py

def morse_to_binary(morse_input):
    """
    Convert '.' to '0' and '-' to '1'
    """
    return ''.join('0' if c == '.' else '1' if c == '-' else '' for c in morse_input)

def binary_to_text(binary_input):
    """
    Convert binary string to ASCII text.
    Assumes 8 bits per character.
    """
    chars = []
    for i in range(0, len(binary_input), 8):
        byte = binary_input[i:i+8]
        if len(byte) < 8:
            break  # ignore incomplete byte
        chars.append(chr(int(byte, 2)))
    return ''.join(chars)

if __name__ == "__main__":
    morse_input = input("Enter sequence of '.' and '-': ").strip()
    binary_string = morse_to_binary(morse_input)
    decoded_text = binary_to_text(binary_string)
    print(decoded_text)

