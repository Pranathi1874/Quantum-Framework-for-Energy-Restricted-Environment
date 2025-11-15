from classical_AES.aes_decrypt_column import aes_decrypt_column

def aes_qkd_decrypt(df, columns, key):
    return aes_decrypt_column(df, columns, key)
