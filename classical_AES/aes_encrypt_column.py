import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
from binascii import unhexlify

def aes_encrypt_column(df, columns, key):
    # Convert hex string key to bytes (if passed as hex string)
    if isinstance(key, str):
        key = unhexlify(key)

    for col in columns:
        encrypted = []
        for val in df[col].astype(str):
            iv = get_random_bytes(16)  # Generate new IV per value
            cipher = AES.new(key, AES.MODE_CBC, iv)
            ct_bytes = cipher.encrypt(pad(val.encode(), AES.block_size))
            encrypted.append(base64.b64encode(iv + ct_bytes).decode())
        df[col] = encrypted
    return df