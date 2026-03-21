import requests
import os
import sys

MODEL_URL = "https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-GGUF/resolve/main/Llama-3.2-3B-Instruct-Q4_K_M.gguf"
FILENAME = "Llama-3.2-3B-Instruct.gguf"

print(f"Bypassing Cloudflare... Downloading model directly from Hugging Face...")

try:
    response = requests.get(MODEL_URL, stream=True)
    response.raise_for_status()
    total_size = int(response.headers.get('content-length', 0))
    block_size = 1024 * 1024 # 1 Megabyte
    downloaded = 0

    with open(FILENAME, 'wb') as f:
        for data in response.iter_content(block_size):
            downloaded += len(data)
            f.write(data)
            # Print progress bar
            done = int(50 * downloaded / total_size)
            percentage = (downloaded / total_size) * 100
            sys.stdout.write(f"\r[{'=' * done}{' ' * (50-done)}] {percentage:.2f}%  ({downloaded // (1024*1024)} MB / {total_size // (1024*1024)} MB)")
            sys.stdout.flush()
    print("\nDownload Complete!")

    # Now create the Modelfile
    print("Creating Modelfile...")
    with open("Modelfile", "w") as mf:
        mf.write(f"FROM ./{FILENAME}\n")
    print("\n==============================================")
    print("SUCCESS! Model downloaded.")
    print("Now run this EXACT command in your terminal:")
    print("ollama create llama3.2:3b -f Modelfile")
    print("==============================================")

except Exception as e:
    print(f"\nError downloading model: {e}")
