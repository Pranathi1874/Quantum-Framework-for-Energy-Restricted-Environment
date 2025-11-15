import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from binascii import unhexlify

def aes_decrypt_column(df, columns, key):
    # Convert hex string key to bytes (AES expects bytes)
    if isinstance(key, str):
        key = unhexlify(key)
    
    for col in columns:
        decrypted = []
        for val in df[col]:
            raw = base64.b64decode(val)
            iv, ct = raw[:16], raw[16:]
            cipher = AES.new(key, AES.MODE_CBC, iv)  # New cipher for each value
            pt = unpad(cipher.decrypt(ct), AES.block_size)
            decrypted.append(pt.decode())
        df[col] = decrypted
    return df