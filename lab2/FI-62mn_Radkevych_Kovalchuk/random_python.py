import random

seed = 911

def generate_sequence(seed):
    start = random.Random(seed)
    number_sequence = [start.randint(0, 2**32 - 1) for i in range(10)]
    key_sequence = [start.getrandbits(128).to_bytes(16, 'big').hex() for i in range(10)]
    return number_sequence, key_sequence

sample1 = generate_sequence(seed)
sample2 = generate_sequence(seed)
if sample1[0] == sample2[0]:
  print(f'The generated number sequences with seed={seed} are identical')
if sample1[1] == sample2[1]:
  print(f'The generated key sequences with seed={seed} are identical')