import time
from cryptography.hazmat.primitives.asymmetric import rsa

def generate_rsa(key_size, runs):
    times = []
    for i in range(runs):
        start = time.perf_counter()
        private_key = rsa.generate_private_key(65537, key_size)
        end = time.perf_counter()
        times.append(round(end - start, 4))
        print(f'RSA-{key_size}, run {i + 1}: {times[-1]} s')
    return times

key_size1 = 2048
times = generate_rsa(key_size1, 5)
print(f'RSA-{key_size1}: min = {min(times)} s, max = {max(times)} s, avg = {round(sum(times)/len(times), 4)} s')

key_size2 = 4096
times = generate_rsa(key_size2, 5)
print(f'RSA-{key_size2}: min = {min(times)} s, max = {max(times)} s, avg = {round(sum(times)/len(times), 4)} s')