import string
import random


def key_man():
    N = 1500

    res = ''.join(random.choices(string.ascii_letters, k=N))

    print("key 1500: " + str(res))
    return str(res)
