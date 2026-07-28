def generate_key(text, key):
    key = key.upper()
    repeated_key = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            repeated_key += key[key_index % len(key)]
            key_index += 1
        else:
            repeated_key += char

    return repeated_key


def encrypt(text, key):
    result = ""
    key = generate_key(text, key)

    for t, k in zip(text, key):
        if t.isalpha():
            shift = ord(k) - ord('A')

            if t.isupper():
                result += chr((ord(t) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(t) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += t

    return result


def decrypt(cipher, key):
    result = ""
    key = generate_key(cipher, key)

    for c, k in zip(cipher, key):
        if c.isalpha():
            shift = ord(k) - ord('A')

            if c.isupper():
                result += chr((ord(c) - ord('A') - shift + 26) % 26 + ord('A'))
            else:
                result += chr((ord(c) - ord('a') - shift + 26) % 26 + ord('a'))
        else:
            result += c

    return result