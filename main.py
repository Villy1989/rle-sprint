"""Decode a validated sequence of lowercase ASCII runs."""
import os


def decode(data):
    # If every run has one digit, slicing extracts both columns in C.
    # Verify the alternating layout before choosing this path.
    letters = data[:-1:2]
    digits = data[1:-1:2]
    if len(letters) == len(digits) and digits.isdigit() and letters.isalpha():
        alphabet = tuple(bytes([i]) for i in range(123))
        return b''.join([alphabet[c] * (n - 48)
                         for c, n in zip(letters, digits)]) + b'\n'
    parts = []
    append = parts.append
    i = 0
    end = len(data) - 1
    while i < end:
        letter = data[i:i+1]
        count = data[i+1] - 48
        i += 2
        while i < end and data[i] < 97:
            count = count * 10 + data[i] - 48
            i += 1
        append(letter * count)
    return b''.join(parts) + b'\n'


source = os.getenv('MAKEFUN_INPUT_DIR', '/input')
target = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(source)[0]
with open(os.path.join(source, name), 'rb') as stream:
    output = decode(stream.read())
with open(os.path.join(target, name[:-3] + '.out'), 'wb') as stream:
    stream.write(output)
