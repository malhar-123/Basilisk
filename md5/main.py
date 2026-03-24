from hashlib import sha256
from hashlib import sha512
from hashlib import md5

def mainFunc():
    print('------------------')
    print('     HASHING')
    print('------------------')
    print('1. SHA512')
    print('2. SHA256')
    print('3. MD5')
    algo = input('Enter your response: ')
    key = input('Enter unhashed text: ')

    if algo == '1':
        hash1 = sha256(key.encode('ascii')).digest()
        print('Hashed value is:' + str(hash1))
    elif algo == '2':
        hash2 = sha512(key.encode('ascii')).digest()
        print('Hashed value is: ' + str(hash2))
    elif algo == '3':
        hash3 = md5(key.encode('ascii')).digest()
        print('Hashed value is:' + str(hash3))


