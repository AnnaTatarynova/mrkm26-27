from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey, X25519PublicKey
)

alice_private_key = X25519PrivateKey.generate()
alice_public_key = alice_private_key.public_key()

bob_private_key = X25519PrivateKey.generate()
bob_public_key = bob_private_key.public_key()

alice_sends = alice_public_key.public_bytes_raw()
bob_sends = bob_public_key.public_bytes_raw()
print('Alice sends:', alice_sends.hex())
print('Bob sends:', bob_sends.hex())
print()

bob_key_received = X25519PublicKey.from_public_bytes(bob_sends)
alice_secret = alice_private_key.exchange(bob_key_received)
print('Alice secret:', alice_secret.hex())

alice_key_received = X25519PublicKey.from_public_bytes(alice_sends)
bob_secret = bob_private_key.exchange(alice_key_received)
print('Bob secret:', bob_secret.hex())
print()

print('Secrets are equal:', alice_secret == bob_secret)