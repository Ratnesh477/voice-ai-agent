def log_latency(start, end):
    latency = (end - start) * 1000
    print(f"Latency: {latency:.2f} ms")