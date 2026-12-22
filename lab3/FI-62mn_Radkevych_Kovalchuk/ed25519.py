from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def verify(public_key, signature, message):
    try:
        public_key.verify(signature, message)
        return True
    except InvalidSignature:
        return False

def show(title, valid):
    print(f'{title}: {"Signature is valid" if valid else "Signature is invalid"}')


private_key = Ed25519PrivateKey.generate()
public_key = private_key.public_key()
print('Public key: ', public_key.public_bytes_raw().hex())

message = 'Test message #1 (original)'.encode('utf-8')
print('Message:', message.decode('utf-8'))
signature = private_key.sign(message)
print(f'Signature ({len(signature)} bytes):', signature.hex())
print()
show('True message', verify(public_key, signature, message))
changed_message = 'Test message #2'.encode('utf-8')
show('Changed message', verify(public_key, signature, changed_message))

another_public_key = Ed25519PrivateKey.generate().public_key()
show('Another public key', verify(another_public_key, signature, message))