from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519

# 1. Генерація пари ключів
private_key = ed25519.Ed25519PrivateKey.generate()
public_key = private_key.public_key()

# 2. Створення підпису
message = b"Rome wasn't built in a day, but it was burned in one."
signature = private_key.sign(message)

# 3. Перевірка валідного підпису
public_key.verify(signature, message)
print("Signature valid")

# 4. Зміна повідомлення та повторна перевірка
modified_message = b"Rome wasn't built in Ukraine, but it was burned in one."
try:
    public_key.verify(signature, modified_message)
except InvalidSignature:
    print("Modified message rejected (InvalidSignature)")
