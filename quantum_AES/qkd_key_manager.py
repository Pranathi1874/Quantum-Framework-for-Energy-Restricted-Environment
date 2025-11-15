from quantum_AES.bb84_simulation import bb84_key_exchange

def generate_qkd_key(eavesdrop=False):
    key, error = bb84_key_exchange(num_bits=256, eavesdrop=eavesdrop)
    detected = error > 11
    return key, error, detected
