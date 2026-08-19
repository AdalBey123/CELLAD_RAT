from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import os

class CryptoManager:
    @staticmethod
    def generate_key():
        return os.urandom(32)
    
    @staticmethod
    def encrypt(data, key):
        cipher = AES.new(key, AES.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(data.encode(), AES.block_size))
        iv = base64.b64encode(cipher.iv).decode('utf-8')
        ct = base64.b64encode(ct_bytes).decode('utf-8')
        return iv + ct
    
    @staticmethod
    def decrypt(data, key):
        iv = base64.b64decode(data[:24])
        ct = base64.b64decode(data[24:])
        cipher = AES.new(key, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AES.block_size)
        return pt.decode('utf-8')
