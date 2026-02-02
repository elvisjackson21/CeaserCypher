import string

alphabet = list(string.ascii_letters)
cipher_message = []
decode = False


def decode_cipher(letters):
    print("Begin decoding a cipher...")
    text = input("Enter your message: ")
    change = int(input("Enter your shift: "))

    for char in text:
        if char in letters:
            #find index
            index = letters.index(char)
            new_index =(index-change)%52
            new_char = alphabet[new_index]

            cipher_message.append(new_char)
        else:
            cipher_message.append(char)

    return "".join(cipher_message)


def create_cipher(letters):
    print("Begin creating a cipher...")
    text = input("Enter your message: ")
    change = int(input("Enter your shift: "))

    for char in text:
        if char in letters:
            #find index
            index = letters.index(char)
            new_index =(index+change)%52
            new_char = alphabet[new_index]

            cipher_message.append(new_char)
        else:
            cipher_message.append(char)

    return "".join(cipher_message)



encoded = create_cipher(alphabet)
print(f"Encoded message: {encoded}")
cipher_message.clear()
decoded = decode_cipher(alphabet)
print(f"Decoded message: {decoded}")