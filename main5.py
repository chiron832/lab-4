#1 ----------------------------------------------------------------------------
#p = 47
#q = 59
#x0 = 121  # ASCII код останньої літери 'y'
#my_text = "dbodaratskyy"
#n_bits = len(my_text) * 8
#
#def bbs_generator(p, q, x0, length):
#    M = p * q
#    x = x0
#    bits = []
#    sequence_x = [x0]
#
#    for _ in range(length):
#        x = (x ** 2) % M
#        sequence_x.append(x)
#        bits.append(x % 2)
#
#    return sequence_x, bits
#
#seq, key_stream = bbs_generator(p, q, x0, n_bits)
#
#def find_period(p, q, x0):
#    M = p * q
#    x = (x0**2) % M
#    T = 1
#    while x != x0:
#        x = (x**2) % M
#        T += 1
#    return T
#
#print(f"Перші 10 значень x_i: {seq[:10]}")
#print(f"Перші 10 бітів потоку: {key_stream[:10]}")
#period = find_period(p, q, 121)
#print(f"Період генератора T = {period}")
#
#
#def encrypt_with_bbs(text, key_stream):
#    encrypted_bits = []
#    text_bits = []
#    for char in text:
#        bits = bin(ord(char))[2:].zfill(8)
#        text_bits.extend([int(b) for b in bits])
#
#    for i in range(len(text_bits)):
#        res = text_bits[i] ^ key_stream[i]
#        encrypted_bits.append(res)
#
#    return encrypted_bits
#
#my_text = "dbodaratskyy"
#
#cipher_bits = encrypt_with_bbs(my_text, key_stream)
#
#print(f"Зашифровані біти (перші 16): {cipher_bits[:16]}")





#2 ----------------------------------------------------------------------------
#def rc4(key, data):
#    S = list(range(256))
#    j = 0
#    for i in range(256):
#        j = (j + S[i] + key[i % len(key)]) % 256
#        S[i], S[j] = S[j], S[i]
#
#    i = j = 0
#    result = []
#    for char in data:
#        i = (i + 1) % 256
#        j = (j + S[i]) % 256
#        S[i], S[j] = S[j], S[i]
#
#        k = S[(S[i] + S[j]) % 256]
#        result.append(ord(char) ^ k)
#
#    return result
#
#
#
#hex_key = "0123456789ABCDEF0123456789ABCDEF"
#key_bytes = bytes.fromhex(hex_key)
#my_text = "dbodaratskyy"
#
#cipher_bytes = rc4(key_bytes, my_text)
#
#print(f"RC4: {bytes(cipher_bytes).hex().upper()}")





#3 ----------------------------------------------------------------------------
#from Crypto.Cipher import Salsa20
#
#hex_key = "A1B2C3D4E5F60718293A4B5C6D7E8F901112131415161718192A2B2C2D2E2F30"
#key = bytes.fromhex(hex_key)
#
#nonce = b'\x00' * 8
#
#my_text = "dbodaratskyy"
#
#cipher = Salsa20.new(key=key, nonce=nonce)
#
#ciphertext = cipher.encrypt(my_text.encode('utf-8'))
#
#print(f"Salsa20: {ciphertext.hex().upper()}")