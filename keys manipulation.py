import string
import random


def key_man(n):

    res = ''.join(random.choices(string.ascii_letters, k=n))

    print("key:" + str(res))
    return str(res)

if __name__ == '__main__':
    key_man(10)
