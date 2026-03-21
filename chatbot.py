import requests
import json
import time

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

QUERIES = [
    "How do I track my order?",
    "My discount code is not working at checkout.",
    "What is your return policy for international shipments?",
    "I received the wrong item in my package, what should I do?",
    "Can I change the shipping address on an order I just placed?",
    "How long does standard shipping usually take?",
    "My package tracking says delivered, but I haven't received it.",
    "Do you offer refunds for items bought on clearance?",
    "How can I contact customer support by phone?",
    "The item I want is out of stock. When will it be back?",
    "I am having trouble resetting my account password.",
    "What payment methods do you accept?",
    "Can I cancel my order before it ships?",
    "My credit card was charged twice for the same order.",
    "Is there a warranty on electronic products?",
    "How do I apply a store credit to my purchase?",
    "The clothing item I bought is too small, can I exchange it for a larger size?",
    "Do you ship to P.O. boxes?",
    "Why is my account locked?",
    "Where can I find the sizing guide for your clothes?"
]

def load_template(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=120)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    print("Loading templates...")
    try:
        zero_shot_template = load_template("prompts/zero_shot_template.txt")
        one_shot_template = load_template("prompts/one_shot_template.txt")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    print("Opening eval/results.md for writing...")
    with open("eval/results.md", "w", encoding='utf-8') as f:
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---|---|---|---|---|---|---|\n")

        for idx, query in enumerate(QUERIES, start=1):
            print(f"Processing Query {idx}: {query}")

            # Zero-Shot
            print("  Generating Zero-Shot response...")
            zero_shot_prompt = zero_shot_template.replace("{query}", query)
            start_time = time.time()
            zero_shot_response = query_ollama(zero_shot_prompt)
            print(f"  Done in {time.time() - start_time:.2f}s")
            
            # Formatting Response
            zs_resp_clean = zero_shot_response.replace('\n', ' ').replace('\r', ' ').replace('|', '\\|')
            f.write(f"| {idx} | {query} | Zero-Shot | {zs_resp_clean} |    |    |    |\n")

            # One-Shot
            print("  Generating One-Shot response...")
            one_shot_prompt = one_shot_template.replace("{query}", query)
            start_time = time.time()
            one_shot_response = query_ollama(one_shot_prompt)
            print(f"  Done in {time.time() - start_time:.2f}s")

            # Formatting Response
            os_resp_clean = one_shot_response.replace('\n', ' ').replace('\r', ' ').replace('|', '\\|')
            f.write(f"| {idx} | {query} | One-Shot | {os_resp_clean} |    |    |    |\n")

    print("Success! Results logged inside eval/results.md")

if __name__ == '__main__':
    main()
