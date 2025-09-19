def encrypt_xor(text, key):
    return ' '.join(format(ord(char) ^ key, '08b') for char in text)


def decrypt_xor(binary_str, key):
    return ''.join(chr(int(b, 2) ^ key) for b in binary_str.split())

