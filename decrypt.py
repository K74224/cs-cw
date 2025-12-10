from main import *
from encrypt import *


def decrypt_block(b,key):
    keys = generate_keys(key)[::-1]
    return des_rounds(b,keys)

def decrypt_text(c,key):
    blocks = [c[i:i+64] for i in range(0,len(c),64)] #split blocks
    bits = ""
    for b in blocks:
        bits += decrypt_block(b,key)
        text = bits_to_text(bits).rstrip("\x00")
    return text
