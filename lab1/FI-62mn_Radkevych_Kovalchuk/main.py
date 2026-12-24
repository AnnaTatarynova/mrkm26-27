import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 1. Генерація криптографічно стійкого ключа (256 біт)
key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# 2. Шифрування тестового повідомлення
nonce = os.urandom(12)  # 96-бітний nonce (рекомендований розмір для GCM)
plaintext = b"Look at him again and ask yourself: what is wrong with this man?"
aad = b"header-v1"
ciphertext = aesgcm.encrypt(nonce, plaintext, None)

# 3. Успішне розшифрування
decrypted = aesgcm.decrypt(nonce, ciphertext, None)
print("Decrypted:", decrypted)

# 4. Модифікація одного байта шифротексту та перевірка відмови
tampered = bytearray(ciphertext)
tampered[-1] ^= 0x01

try:
    aesgcm.decrypt(nonce, bytes(tampered), aad)
except InvalidTag:
    print("Tampered ciphertext rejected (InvalidTag)")
