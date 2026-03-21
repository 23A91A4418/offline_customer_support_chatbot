# 🛡️ Offline AI Customer Support Chatbot

An entirely localized, privacy-first customer support chatbot built utilizing Meta's **Llama 3.2 (3B)** and **Ollama**. 

This project explores how e-commerce companies can leverage powerful Large Language Models (LLMs) to automate routine customer inquiries without ever sending sensitive user data (like addresses, names, or order histories) to third-party APIs (such as OpenAI or Google).

---

## 🎯 Project Overview

In the modern e-commerce landscape, privacy is a massive concern under regulations like GDPR and CCPA. By running an AI model on-premise, companies eliminate third-party data breaches. 

This repository tests the feasibility of local AI support by:
1. Simulating an offline server environment with **Ollama**.
2. Querying the small yet capable **Llama 3.2 3B** model using a Python script.
3. Evaluating the dramatic difference between **Zero-Shot** and **One-Shot** prompt engineering strategies on 20 distinct, real-world customer support scenarios.

---

## 🛠️ Tech Stack & Key Concepts

- **[Ollama](https://ollama.com/)**: A lightweight inference engine that runs LLMs natively on your own hardware, exposing a secure, local API.
- **Llama 3.2 (3B)**: Meta's open-weights model, optimized specifically to run quickly on standard consumer laptops without needing an expensive GPU.
- **Prompt Engineering**: Designing the perfect input instructions to shape the AI's "personality" and accuracy.
  - *Zero-Shot*: Giving the AI instructions with NO prior examples. (Result = Factual, but robotic)
  - *One-Shot*: Giving the AI instructions + ONE perfect example. (Result = Friendly, empathetic, and professional)

---

## 📂 Project Structure

- **`chatbot.py`**: The core Python orchestration script. Connects to Ollama, parses the prompts, iterates over 20 test queries, and generates answers.
- **`prompts/`**: 
  - `zero_shot_template.txt`: Baseline persona instructions.
  - `one_shot_template.txt`: Persona instructions + one exemplary support interaction.
- **`eval/results.md`**: The raw output. A detailed Markdown table mapping out every query, the two generated responses, and a manual grading rubric (1-5 points for Relevance, Coherence, and Helpfulness).
- **`setup.md`**: Simple guide on installing requirements and running the script.
- **`report.md`**: The final analytical findings of the experiment and the AI's capabilities.
- **`download_model.py`**: Utility script to manually fetch the model file from Hugging Face if Ollama's servers are blocked by firewalls.

---

## 🚀 Getting Started

Want to run this entirely on your own computer? Check out the **[setup.md](setup.md)** file for a quick 5-minute installation guide!