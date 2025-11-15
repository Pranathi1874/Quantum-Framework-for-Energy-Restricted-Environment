import os
from classical_AES.aes_encrypt_column import aes_encrypt_column
from classical_AES.aes_decrypt_column import aes_decrypt_column
from utils.metrics import measure, log_performance
from utils.dataset_utils import load_dataset, save_dataset

#dataset_path = "data/dataset.csv"
# python -m classical_AES.demo_aes_plain
# python -m quantum_AES.demo_aes_qkd
dataset_path = "D:\\Major proj\\health_data.csv"
enc_out = "results/encrypted_dataset_AES.csv"
dec_out = "results/decrypted_dataset_AES.csv"
log_file = "results/performance_log.csv"
#columns = ["TotalSteps", "TotalDistance"]
columns = ["Heart_Rate_Accuracy_Percent", "Step_Count_Accuracy_Percent"]

df = load_dataset(dataset_path)

# Generate AES key (shared openly)
key = os.urandom(16).hex()
print(f"[AES] Encryption key (shared openly): {key}")

# Encrypt
enc_df, enc_time, cpu_enc = measure(aes_encrypt_column, df.copy(), columns, key)
save_dataset(enc_df, enc_out)
print(f"Encrypted {columns} in {enc_time:.4f}s | CPU usage: {cpu_enc:.2f}%")

# Decrypt (Receiver and Eve)
dec_df, dec_time, cpu_dec = measure(aes_decrypt_column, enc_df.copy(), columns, key)
save_dataset(dec_df, dec_out)
print(f"Receiver & Eve both decrypted successfully in {dec_time:.4f}s | CPU usage: {cpu_dec:.2f}%")

# Combined CPU usage
avg_cpu = (cpu_enc + cpu_dec) / 2
#print(f"Total AES Computation Power (Device Only): {avg_cpu + 5:.2f} %")
print(f"Total AES Computation Power (Device Only): {avg_cpu:.2f} %")

# Log results
log_performance(log_file, ["1", "AES Only", ",".join(columns),
                           enc_time + dec_time, avg_cpu, "No", "No"])
