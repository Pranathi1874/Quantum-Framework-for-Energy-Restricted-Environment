from utils.metrics import measure, log_performance
from utils.dataset_utils import load_dataset, save_dataset
from quantum_AES.qkd_key_manager import generate_qkd_key
from quantum_AES.aes_qkd_encrypt_column import aes_qkd_encrypt
from quantum_AES.aes_qkd_decrypt_column import aes_qkd_decrypt

#dataset_path = "data/dataset.csv"
dataset_path = "D:\\Major proj\\health_data.csv"
enc_out = "results/encrypted_dataset_QKD.csv"
dec_out = "results/decrypted_dataset_QKD.csv"
log_file = "results/performance_log.csv"
#columns = ["TotalSteps", "TotalDistance"]
columns = ["Heart_Rate_Accuracy_Percent", "Step_Count_Accuracy_Percent"]

# --- Case 1: AES + QKD with Eve ---
key, error, detected = generate_qkd_key(eavesdrop=True)
print(f"[QKD+AES] Error rate with Eve: {error:.2f}% | Detected={detected}")

if not detected:
    df = load_dataset(dataset_path)
    enc_df, enc_time, cpu_enc = measure(aes_qkd_encrypt, df.copy(), columns, key)
    save_dataset(enc_df, enc_out)
    dec_df, dec_time, cpu_dec = measure(aes_qkd_decrypt, enc_df.copy(), columns, key)
    save_dataset(dec_df, dec_out)
    avg_cpu = (cpu_enc + cpu_dec) / 2
    print(f"Eve Undetected – Encryption {enc_time + dec_time:.4f}s | Avg CPU: {avg_cpu:.2f}%")
else:
    print("Eavesdropping detected – key discarded (No encryption performed)")
    enc_time = dec_time = cpu_enc = cpu_dec = avg_cpu = 0

log_performance(log_file, ["2", "AES+QKD (Eve)", ",".join(columns),
                           enc_time + dec_time, avg_cpu, "Yes", detected])

# --- Case 2: AES + QKD without Eve ---
key, error, detected = generate_qkd_key(eavesdrop=False)
print(f"[QKD+AES] Error rate without Eve: {error:.2f}% | Detected={detected}")

df = load_dataset(dataset_path)
enc_df, enc_time, cpu_enc = measure(aes_qkd_encrypt, df.copy(), columns, key)
save_dataset(enc_df, enc_out)
dec_df, dec_time, cpu_dec = measure(aes_qkd_decrypt, enc_df.copy(), columns, key)
save_dataset(dec_df, dec_out)
avg_cpu = (cpu_enc + cpu_dec) / 2
print(f"No Eavesdropping – Secure Encryption {enc_time + dec_time:.4f}s | Avg CPU: {avg_cpu:.2f}%")

log_performance(log_file, ["3", "AES+QKD (Secure)", ",".join(columns),
                           enc_time + dec_time, avg_cpu, "No", detected])
#python -m classical_AES.demo_aes_plain
