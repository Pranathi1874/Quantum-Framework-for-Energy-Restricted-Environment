import time, psutil, os, csv

def measure(func, *args, **kwargs):
    start_time = time.perf_counter()
    start_cpu = psutil.cpu_percent(interval=None)
    result = func(*args, **kwargs)
    end_time = time.perf_counter()
    end_cpu = psutil.cpu_percent(interval=None)
    return result, round(end_time - start_time, 4), end_cpu

def log_performance(file, data):
    header = ["Scenario","Algorithm","Columns","Time(s)","CPU%","Eavesdropped","Detected"]
    exists = os.path.exists(file)
    with open(file, "a", newline="") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(header)
        writer.writerow(data)
