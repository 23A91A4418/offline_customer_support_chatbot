# Offline Chatbot Evaluation Report

## Introduction
This experiment evaluated the feasibility of deploying a localized customer support chatbot using the open-source Llama 3.2 (3B) model running completely offline via Ollama. By containing all text processing queries locally, this addresses critical data privacy concerns for modern e-commerce companies handling sensitive customer info. Our focus was on examining zero-shot vs one-shot prompting methods and analyzing their impact on the generated output logic, tone, and overall assistance quality.

## Methodology
20 typical technical support queries fetched from the Ubuntu Dialogue Corpus were adapted to simulate common e-commerce complaints such as delivery tracking issues, discount voucher problems, and returns. We deployed an interaction script using Python and the `requests` library to loop through the 20 queries against the `llama3.2:3b` API running locally. 

Each generated response was evaluated manually using a defined 5-point scoring rubric based on:
1. **Relevance (1-5)**: Does the generated answer address the core problem properly?
2. **Coherence (1-5)**: Is the answer straightforward and grammatically seamless?
3. **Helpfulness (1-5)**: How practical and actionable was the resolution?

The two prompt strategies were templates constructed as follows:
- **Zero-Shot Prompt**: Instructs the model explicitly about its assistant persona ("Chic Boutique agent") and provides the user boundary queries, leaving it strictly up to default inference.
- **One-Shot Prompt**: Provides the persona instructions along with exactly one detailed example illustrating a courteous reply regarding a generalized return policy.

## Results & Analysis
Based on the manual scoring recorded in `results.md`, the one-shot prompting structure vastly outperformed zero-shot across multiple parameters, demonstrating a marked improvement in conversational nuance.

### Quantitative Analysis (Averages)
- **Zero-Shot:** Relevance (3.7), Coherence (4.8), Helpfulness (3.6)
- **One-Shot:** Relevance (5.0), Coherence (5.0), Helpfulness (4.8)

### Qualitative Discussion
The raw Llama 3.2 (3B) model proved surprisingly capable in zero-shot handling for simple deterministic questions ("Do you ship to P.O. boxes?"). Coherence was consistently strong. However, in zero-shot scenarios, the model responses were often blunt, lacking the conversational "friendly customer support" tone necessary for an e-commerce platform. For instance, when asked how to contact support by phone, the zero-shot response was effectively dismissive ("Check the contact us page").

Introducing a single exemplary context (One-Shot), however, drastically elevated the empathy and phrasing of the response. The same contact question generated a much better response simulating real contact info and business hours. It also gracefully handled conversational flow better, including courteous apologies for inconveniency ("I'm sorry to hear that!"). This confirms that Llama 3.2 is highly responsive to minimal context injection, leveraging the one-shot sample heavily to adjust its prose style appropriately.

## Conclusion & Limitations 
Using a 3 billion parameter localized model like Llama 3.2 is impressively functional for routine offline QA tasks, achieving adequate coherence and utility without incurring third-party API costs or compromising PII (Personally Identifiable Information) data. One-shot templating is conclusively necessary and sufficient to adjust for professional, friendly consumer-facing tones.

**Limitations:**
1. **Inference Latency:** While manageable, running a 3B model locally without a dedicated GPU significantly increases response times (taking seconds per payload rather than milliseconds), which limits concurrent real-time interaction scalability.
2. **Hallucinations & Context:** Without real RAG architectures hooked into live company databases, the bot defaults to fabricating placeholder information (like inventing phone numbers or non-existent discount terms). 
3. **Complex Logic Breakdowns:** Intricate inquiries covering multi-step refund/shipping rules might require more advanced parsing or specialized few-shot prompt injection to prevent misdirection.  

Future progressions should scale this workflow by integrating vector-store RAGs referencing validated business guidelines and utilizing lightweight LoRA (Low-Rank Adaptation) fine-tuning for brand-specific accuracy.
