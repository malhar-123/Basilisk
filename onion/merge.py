import random
import string

def key_gen(size):
    key = ""
    for i in range(size):
        charachter = random.choice(string.ascii_letters + string.digits)
        key = key + charachter
    return key

#print(key_gen(420))
def onionShuffle(string):
    str1 = ""
    str2 = ""
    i = 0
    for char in string:
        if i==0:
           str1 = str1 + char
           i = 1
        elif i == 1:
             str2 = str2 + char
             i = 0
    shuffledStr = str1 + str2
    return shuffledStr


def keyMerger(enigmaPubKey,rsaPubKey,symKey):

    key = str(enigmaPubKey) + str(rsaPubKey) + str(symKey) + key_gen(420)
    print(onionShuffle(key))




def onionDeShuffle(string):
    finalStr = ''
    arr1 = slice(0, round(len(string) / 2))
    arr2 = slice(round(len(string) / 2), round(len(string)))
    str1 = string[arr1]
    str2 = string[arr2]
    try:
        for j in range(len(string)):
            if str1[j]:
                finalStr = finalStr + str1[j]
            if str2[j]:
                finalStr = finalStr + str2[j]
    except IndexError:
        pass
    return finalStr

def keyBreaker(publicKey):
    onionDeShuffle(publicKey)

    enigmaPubKey = str(publicKey)[0:1499]
    rsaPubKey = str(publicKey)[1500:2523]
    symKey = str(publicKey)[2524:2652]
    print(enigmaPubKey)
    print(rsaPubKey)
    print(symKey)






if __name__ == "__main__":
    keyBreaker("rDXNMUAnUCRJPPC0YpYn16c2KITmHv4tAckm7Fpt593mTOzFFSVxeJOYz5rTdlkqCzvABOldbC1QyyuB6EqeGItn3AB4gZl1A39cd6zDMvc2qt2bstZNvaZu6JusBX6q2JJaqNB6fnpOi9WuYbuBJklVCLsGdL9kLKSaE6GQKiViefvrKmjU2lBxLmv0XgMzPLeOI9RhG6XR4mcHAN0Jh4rXUKEIqlg0h7DyFQcALM524tuUZ6wnp2QvQu5S24OWdXyemSL2YtBd6vAGbMT3lPTCu04jYb1VZHlFROZujf1VsPbVIVPWt3PZUuhoSdi8eQCIA93qbNlUgj0gKOifOGeCi3VRUInwMptH8qpoNvoHfA4iXFa4MqeVAGQQ3mTgrcDL8u9Mm0xCCh2wyHCXAadKa5zuZi7DLI1hXFvAzUv6AupN4f8iuhv3NOJAxyYQAQmeCdlSiciFvAhUJ34vqyrOyMGFwGO4CPkzjzCCGPBtn9wuY7aHPgfNwQbTBbBct0NXstym26rFdmS6sm279js3huzRtuT7IxklYMPItU5GnaC7t2prgpdRoFg01RdMDv6kHay61BNvZw25oDzi8KhlKWoYsHefveKfOLgwX1y7SQGQu2d88RmNQnRP5B2HxyFYntfaEudSggIZL7xgbiP1IRbN7zQ3lfmIc2bTC0Y4PxpUG3s4VN2juIEfFe0eD78WmlzmaGHyW03qbWmJEoTkwfbKe92w28f4I8rZcn8A98jSO5yS3csiQf1w4X9oapuAP08b2PRXHJldm63WsUEHhyrLloXhJuQieUKztQM6TLzPstiRTmOdeF7iOvORNHNEZZxjDNIDBLJENTVuOc7jRZEWQjsp6N0sRhufEq2aztmo63RPX9BpJdYFue8Li8e5RTPz6Iy2VVnzhgfkgzk1vgL9rMQKyC0mznvevnURPuJUr4f5aIOHKg81OW4FYFfYpDMipqACEESy6vt5pmuLwLTOBJLhBZ9GDY9ifS24OWdAGQQ3mTgrcDL8u9Mm0xCCh2wyHCXAadKa5zuZi7DLI1hXFvAzUv6AupN4f8iuhv3NOJAxyYQAQmeCdlSiciFvAhUJ34vqyrOyMGFwGO4CPkzjzCCGPBtn9wuY7aHPgfNwQbTBbBct0NXstym26rFdmS6sm279js3huzRtuT7IxklYMPItU5GnaC7t2prgpdRoFg01RdMDv6kHay61BNvZw25oDzi8KhlKWoYsHefveKfOLgwX1y7SQGQu2d88RmNaAvGKQJQn3qmETZgpr3crDNLS8suh9GM4my0rxXCjCQhf2TwTycHpCCX4AAaYdtKlv6qakqy1hcDhm3moYKU8NaM1AerzQAmhC5CDIHUgJvDu42sMrSQ0Mh2KKD3WwqQfRl2SUDIFGyrrOmH0QY4E06NQ2ZTR0VU3Ky5CCBAIWVmB0T9WAhQLKyimrNfSNhPHXAFrSoQsBDW0DPnIw6T224RfQAk9I7TqRVgVzEbzmI4chFmnlpQ3hNyiRa8FxRtPMgHSaPcZqTksj1LyOSO5yS3csiQf1w4X9oapuAP08b2PRXHJldm63WsUEHhyrLloXhJuQieUKztQM6TLzPstiRTmOdeF7iOvORNHNEZZxjDNIDBLJENTVuOc7jRZEWQjsp6N0sRhufEq2aztmo63RPX9BpJdYFue8Li8e5RTPz6Iy2VVnzhgfkgzk1vgL9rMQKyC0mznvevnURPuJUr4f5aIOHKg81OW4FYFfYpDMipqACEESy6vt5pmuLwLTOBJLhBZ9GDY9ifDL80CeXHmzs5J9qJHoGzCZ5AFtLDpLFdl5F8LuUoJdrfIqKqqufzHOvTpfvfWTkpILuDjKheiQ5zT1lXYFOaxAK7rj41RRebyoS43WAtGbRUWtb8fK8MikKP9zoLOavKJnqEZp3rNSshG4yrXjQfTTcpC4AYtqfQbEKNQRCrf6EMc62ZPqAT1tf2y4lNKwJpLHx2FL2e4JHPGwYdFQqsKhvfAvvVFe8nzp7prBTnrm3bTVrytHhT5sr3svfC3Sb3gf3BUNgGcZccwDzpAHe1pUFrWfM6pUv8ef822g5TJISl9oaj3vwgdoKGePktHT3qXwREp4yun3IqprrgrkT1yAAURi2pJGHgC7tq2JbEX63XQ4w95d6DfSCm56fsamUA6OHw45QXVbk6tfsDo6vYiqHigu7NegbDkFkCCU817qex6Kzne2AEQ8zfeE3NKYpa5YHUDiQoOqZjiAQcdlWKcMYf9IL3hzQzvc2JKt49n5jYQwawC0iorDXNMUAnUCRJPPC0YpYn16c2KITmHv4tAckm7Fpt593mTOzFFSVxeJOYz5rTdlkqCzvABOldbC1QyyuB6EqeGItn3AB4gZl1A39cd6zDMvc2qt2bstZNvaZu6JusBX6q2JJaqNB6fnpOi9WuYbuBJklVCLsGdL9kLKSaE6GQKiViefvrKmjU2lBxLmv0XgMzPLeOI9RhG6XR4mcHAN0Jh4rXUKEIqlg0h7DyFQcALM524tuUZ6wnp2QvQuDL80CeavKJnqEZp3rNSshG4yrXjQfTTcpC4AYtqfQbEKNQRCrf6EMc62ZPqAT1tf2y4lNKwJpLHx2FL2e4JHPGwYdFQqsKhvfAvvVFe8nzp7prBTnrm3bTVrytHhT5sr3svfC3Sb3gf3BUNgGcZccwDzpAHe1pUFrWfM6pUv8ef822g5TJISl9oaj3vwgdoKGePktHT3qXwREp4yun3IqprrgrkT1yAAURi2pJGHgC7tq2JbEX63XQ4w95d6DfSCm56fsarSDOX5NyMSU3AcnsUiCQRfJ1PwP4CX09YopaYpnu1A6Pc028KbI2TPmRHXvH4JtlyZUQx9KL0WulU04qagq6aPrdeG5ZSnqfXk3KzSZqLcZyRgNk2N57FLCPJj5Etd83mDxMA1ry8fa2KRjspFVIIgp3RrF2d8TLMMJRC3bpL4sdRzoG47WwCJwd7QyUh5UENSvrsfx5KEVX2AOYNRrMY8uF6AbFoh7LsUCwTRdTDCF8I3A3D67347UJLsfR4H1h1vvmPkaqlYvSBiZBYx")
