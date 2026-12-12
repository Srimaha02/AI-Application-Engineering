# Day 03 — Tokenization: How Text Becomes Tokens

Understanding how text is converted into smaller units that Large Language Models can process.

## 📚 What I Learned

- What are tokens and tokenization?
- Word count vs token count
- Subword tokenization
- Byte Pair Encoding (BPE)
- WordPiece and Unigram
- Vocabulary and Token IDs
- Special tokens: BOS, EOS, PAD, UNK
- Context window and token limits
- Tokenizer compatibility with pretrained models
- Tokenization vs document chunking

## 🧠 Key Concepts

| Concept | Key Understanding |
|---|---|
| Token | A unit of text processed by a model |
| Tokenization | Converting text into tokens |
| Token ID | Numeric identifier assigned to a token |
| Vocabulary | Collection of tokens understood by a tokenizer |
| Subword | Breaking unfamiliar words into reusable pieces |
| BPE | Builds token units by merging frequent adjacent pairs |
| Context Window | Maximum token capacity available to a model |
| Chunking | Dividing documents into smaller meaningful sections |

## 🛠️ Practical — Tokenizer Playground

Built a Python experiment using the `tiktoken` library.

**Tools used:**
- Python
- tiktoken
- `cl100k_base` encoding

**Experiments performed:**
- English sentence tokenization
- Long technical words
- Punctuation handling
- Single vs multiple whitespace
- Tamil and Tanglish text
- Token IDs and token byte representations

## 🔍 Observations

- One word does not always equal one token.
- Additional whitespace can change token count.
- Technical words can be split into multiple tokens.
- Different tokenizers can produce different token counts and IDs.
- Tamil and Tanglish text can tokenize differently from English.

## 💡 Key Takeaway

Tokenization is the first step in converting text into a representation that an LLM can process. Understanding tokens helps developers manage context limits, API usage and multilingual inputs.

## ▶️ How to Run

1. Install Python.
2. Install the dependency:

```bash
pip install tiktoken
```

3. Run the experiment:

```bash
python tokenizer_lab.py
```

## ✍️ Medium Article

https://medium.com/@srim7854/llm-tokenization-how-text-becomes-something-an-ai-can-understand-135167fe11c7?sharedUserId=srim7854

## 💼 LinkedIn

https://lnkd.in/p/g_jD4TT3

---
