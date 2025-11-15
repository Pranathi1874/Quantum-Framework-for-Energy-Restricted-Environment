import random
def bb84_key_exchange(num_bits=128, eavesdrop=False):
    alice_bits = [random.randint(0,1) for _ in range(num_bits)]
    alice_bases = [random.randint(0,1) for _ in range(num_bits)]
    if eavesdrop:
        eve_bases = [random.randint(0,1) for _ in range(num_bits)]
        bob_bases = [random.randint(0,1) for _ in range(num_bits)]
        bob_bits = []
        for i in range(num_bits):
            if eve_bases[i] == alice_bases[i]:
                eve_bit = alice_bits[i]
            else:
                eve_bit = random.randint(0,1)
            if bob_bases[i] == eve_bases[i]:
                bob_bits.append(eve_bit)
            else:
                bob_bits.append(random.randint(0,1))
    else:
        bob_bases = [random.randint(0,1) for _ in range(num_bits)]
        bob_bits = [alice_bits[i] if alice_bases[i]==bob_bases[i] else random.randint(0,1)
                    for i in range(num_bits)]
    sifted_alice, sifted_bob = [], []
    for i in range(num_bits):
        if alice_bases[i]==bob_bases[i]:
            sifted_alice.append(alice_bits[i])
            sifted_bob.append(bob_bits[i])
    error_rate = sum(a!=b for a,b in zip(sifted_alice,sifted_bob))/max(1,len(sifted_alice))
    key_bits = sifted_alice[:16]
    key_bytes = int("".join(str(b) for b in key_bits),2).to_bytes(16,'big')
    return key_bytes, round(error_rate*100,2)
