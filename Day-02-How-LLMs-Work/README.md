# Day 02 — How LLMs Actually Work

Understanding the internal workflow behind Large Language Models (LLMs).

## 📚 What I Learned

- AI, ML, Deep Learning, NLP and LLMs
- Neural networks and layers
- Parameters, weights and hyperparameters
- Training vs Inference
- Pretraining and next-token prediction
- How LLMs generate responses
- Hallucinations and their limitations
- KV Cache and its role in inference

## ⚙️ How an LLM Works

The basic text-generation pipeline:

1. User enters a prompt.
2. Tokenizer converts text into tokens.
3. Tokens are converted into token IDs.
4. Embedding layer creates vector representations.
5. Transformer processes the representations.
6. Model produces logits and probabilities.
7. A decoding strategy selects the next token.
8. The process repeats until generation ends.

## 🧠 Important Concepts

| Concept | Key Understanding |
|---|---|
| Parameters | Learned values inside a model |
| Training | The process of learning from data |
| Inference | Using a trained model to generate output |
| Pretraining | Learning general patterns from large datasets |
| Next-token prediction | Predicting the next token based on context |
| Hallucination | Generating information that may be incorrect |
| KV Cache | Reusing previous attention computations during generation |

## 🔍 Training vs Inference

- Training: Model learns patterns by adjusting its parameters.
- Inference: Model uses its learned parameters to generate responses.

## 💡 Key Takeaway

An LLM does not simply search for and retrieve a stored answer. It generates text by predicting tokens based on the context it receives and patterns learned during training.

## 📝 Practical / Visual Notes

This day focused on understanding the LLM pipeline and its internal concepts.

No separate coding project was completed for this day. The pipeline explanation and architecture notes serve as the learning artifact.

## ✍️ Medium Article

https://medium.com/@srim7854/how-do-large-language-models-actually-work-a-beginners-guide-4d9573f3540d?sharedUserId=srim7854

## 💼 LinkedIn

https://lnkd.in/p/g68nqFhc

---
