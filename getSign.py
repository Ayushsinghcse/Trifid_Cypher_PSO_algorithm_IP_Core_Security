# import ctypes 
# from pathlib import Path

# # lib_path = Path("C:/lab/trifid_Project/trifid.dll").resolve()
# # lib = ctypes.CDLL(str(lib_path))
# lib = ctypes.CDLL("./trifid.dll")

# lib.trifid.argtypes=[ctypes.c_char_p]
# lib.trifid.restype = ctypes.c_char_p 

# res = lib.trifid(b"AXB$ZYT")

# print(res.decode("utf-8"))
import time

from FA_DSE import FA_DES
from trifid_bin import trifid
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64
import binascii

def getSHA512(key):
    # size1024 = key 
    # while(len(size1024)<1024):
    #     size1024+=key 

    # size1024 = size1024[:1024]

    # byte_input = int(size1024, 2).to_bytes(1024 // 8, byteorder='big')  # 1024 bits / 8 = 128 bytes

    # # Compute SHA-512 hash
    # hash_obj = hashlib.sha512(byte_input)
    # hash_bytes = hash_obj.digest()  # This is 64 bytes (512 bits)

    # hash_binary = ''.join(f'{byte:08b}' for byte in hash_bytes)  # each byte -> 8-bit binary

    # print("SHA-512 hash (512-bit binary):")
    # print(hash_binary)

    # return hash_binary

    HashedPassword=hashlib.sha512(key.encode('utf-8')).hexdigest()
    by_data = bytes.fromhex(HashedPassword)
    hash_bin=''.join(f'{b:08b}' for b in by_data)
    # onval = "16788755a0b66ee0f793ed25f7354ad68be0e69bb6dd87b9e55d310476ca1a6d219b428bf2eba1541df98ee11b2c974b98844fbb7b718fc4a13cd38fbd69ae83"
    # byte_data = bytes.fromhex(onval)
    # onres = ''.join(f'{b:08b}' for b in byte_data)
    print("SHA512:  ",hash_bin)

    print()
    # print(onres)
    return hash_bin




def getAES(raw, key,mode="encrypt"):

    # binKey = key
    # while(len(binKey)<=128):
    #     binKey+=key 
    # binKey=binKey[:128]

    # def binary_to_bytes(bin_str):
    #     return int(bin_str, 2).to_bytes(16, byteorder='big')
    
    # def bytes_to_binary(b):
    #     return bin(int.from_bytes(b, byteorder='big'))[2:].zfill(128)
    
    # # Convert input to bytes
    # data = binary_to_bytes(binKey)
    
    # # AES-128 cipher in ECB mode
    # cipher = Cipher(algorithms.AES(key_enc), modes.ECB(), backend=default_backend())
    
    # if mode == "encrypt":
    #     encryptor = cipher.encryptor()
    #     result = encryptor.update(data) + encryptor.finalize()
    # elif mode == "decrypt":
    #     decryptor = cipher.decryptor()
    #     result = decryptor.update(data) + decryptor.finalize()
    # else:
    #     raise ValueError("Mode must be 'encrypt' or 'decrypt'")
    

    # print("128 bit AES encrypted key: ", bytes_to_binary(result))
    # return bytes_to_binary(result)
    raw = raw.encode("utf-8")

    cipher = AES.new(key, AES.MODE_ECB)


    msg_en = cipher.encrypt(raw)
    hex_ct = binascii.hexlify(msg_en)
    # print("in hexa value: ", hex_ct)
    bin_ct = bin(int(hex_ct, 16))[2:].zfill(len(msg_en) * 8)
    # print()
    print("Ciphertext (binary):", bin_ct[:128])
    return bin_ct[:128]
# def decrypt(enc):
#         enc = base64.b64decode(enc)
#         cipher = AES.new(key.encode('utf-8'), AES.MODE_ECB)
#         return unpad(cipher.decrypt(enc),16)


def getSign(key,matrix):
    sign = trifid(key,matrix)
    return sign


if __name__ == "__main__":

    startTime = time.time()
    key = "ABCDIIASECURITY"
    matrix = "V$QAWSEDRFTGYHUJIKOLPZMXNCB"
    # matrix = input()
    binBitsFromKey =  getSign(key,matrix)
    
    print("the trifid_cypher: ",binBitsFromKey)
    print("length: ", len(binBitsFromKey))
    encryptionKey = b'1100001011111011'
    print()
    SHA512_process_sign1 = getSHA512(binBitsFromKey)
    print()

    AES_process_sign2 = getAES(binBitsFromKey,encryptionKey)

    print()

    finalSign = SHA512_process_sign1+AES_process_sign2

    print("concatenate final sign: ",finalSign)
    FA_DES(finalSign,startTime)
    print("length :",len(finalSign))

    endTime = time.time()

    print("full Apprach Exploration Time: ", endTime-startTime)
