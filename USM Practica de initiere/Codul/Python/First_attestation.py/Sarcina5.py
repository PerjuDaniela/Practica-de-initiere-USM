# Șir de caractere criptat
my_string = 'nlbolyjccblyszlblzsclnclmxzijc'
# Dicționar de criptare
secret_dict = {
    'v': 'w',
    'x': 'y',
    'i': 'h',
    'q': 'l',
    'c': 'n',
    'o': 'm',
    'b': 'a',
    'f': 'r',
    'j': 'o',
    's': 'e',
    'z': 't',
    'g': 'k',
    'l': ' ',
    'k': 'c',
    'm': 'p',
    'n': 'i',
    'w': 's',
    'd': 'f',
    'u': 'u',
    'r': 'd',
    'e': 'x',
    'y': 'g'
}
# Descifrăm șirul
decrypted_chars = []
for char in my_string:
    # Dacă caracterul există în dicționar, îl înlocuim
    if char in secret_dict:
        decrypted_chars.append(secret_dict[char])
    else:
        # Dacă nu există, păstrăm caracterul neschimbat
        decrypted_chars.append(char)

# Transformăm lista în șir de caractere
decrypted_string = ''.join(decrypted_chars)

# Afișăm rezultatul
print(f"Șir criptat: {my_string}")
print(f"Șir descifrat: {decrypted_string}")