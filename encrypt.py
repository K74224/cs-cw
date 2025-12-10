from main import *

SHIFT_SCHEDULE = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1 ]

def generate_keys(key):
    key_56= permute(key,PC1) # key reduced from 64 bit to 56 bit after permute with PC1
    Left_Key,Right_Key = key_56[:28],key_56[28:]
    keys_48 = []
    for i in SHIFT_SCHEDULE:
        Left_Key = Left_Key[i:]+Left_Key[:i] # shift to left
        Right_Key = Right_Key[i:]+Right_Key[:i] # shift to left
        keys_48.append(permute(Left_Key+Right_Key,PC2)) # key reduced from 56 bit to 48 bit after permute with PC2
    return keys_48

#-----------------------------------------------
def sbox_substitution(bits): #take first bit and last bit this indicates number of rows and the middle 4 bits this indicated number of column
    f = ""
    for i in range(8):
        block = bits[i*6:(i+1)*6]
        row = int(block[0]+block[5],2)
        col = int(block[1:5],2)
        f += format(SBOX[i][row][col],"04b")
    return f

def feistel(R,K):
    ER = permute(R,E)
    x = "".join("0" if x == y else "1"for x,y in zip(ER,K)) # XOR
    s = sbox_substitution(x)
    return permute(s,P)

#---------------------------------------
def des_rounds(block,keys):
    block = permute(block, IP)
    Left_block , Right_block = block[:32], block[32:]
    for K in keys:
        Left_block,Right_block = Right_block,"".join("0" if x == y else "1"for x,y in zip(Left_block,feistel(Right_block,K)))
        final_block = Right_block + Left_block 
    return permute(final_block,FP)

def encrypt_block(b,key):
    keys = generate_keys(key)
    return des_rounds(b,keys)

def encrypt_text(text,key):
    bits = "".join(format(ord(c),"08b") for c in text) # text to bits
    bits = pad_to_64(bits)
    blocks = [bits[i:i+64] for i in range(0,len(bits),64)] #split blocks
    cipher = ""
    for b in blocks:
        cipher += encrypt_block(b,key)
    return cipher