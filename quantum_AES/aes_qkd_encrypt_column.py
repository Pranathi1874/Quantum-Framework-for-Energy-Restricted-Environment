from classical_AES.aes_encrypt_column import aes_encrypt_column

def aes_qkd_encrypt(df, columns, key):
    return aes_encrypt_column(df, columns, key)
