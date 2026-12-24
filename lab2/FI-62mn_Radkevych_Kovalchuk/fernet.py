import base64
from cryptography.fernet import Fernet

print('Launch #1:')
keys = [Fernet.generate_key() for i in range(10)]
counter = 1
for key in keys:
    key_bytes = base64.urlsafe_b64decode(key)
    key_hex = key_bytes.hex()
    print(f'Key {counter}: {key_hex}')
    counter += 1

print('Launch #2:')
keys = [Fernet.generate_key() for i in range(10)]
counter = 1
for key in keys:
    key_bytes = base64.urlsafe_b64decode(key)
    key_hex = key_bytes.hex()
    print(f'Key {counter}: {key_hex}')
    counter += 1