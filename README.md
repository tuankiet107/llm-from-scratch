# LLM from Scratch

Learn to build a language model, from Python fundamentals to a mini GPT.
The source code is organized by topic, following the learning sequence from `01` to `09`.

```text
llm-from-scratch/
├── 01-python-fundamentals/
│   ├── variables.py
│   ├── lists.py
│   ├── dictionaries.py
│   ├── sets.py
│   └── loops.py
├── 02-tokenization/
│   ├── token_frequency.py
│   ├── build_vocabulary.py
│   ├── encode_decode.py
│   └── bpe_tokenizer.py
├── 03-math-fundamentals/
│   ├── vectors.py
│   ├── matrices.py
│   └── softmax.py
├── 04-numpy/
├── 05-pytorch/
├── 06-embeddings/
├── 07-attention/
├── 08-transformers/
├── 09-build-mini-gpt/
├── exercises/
├── notes/
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the lessons

```bash
python 02-tokenization/token_frequency.py
python 02-tokenization/build_vocabulary.py
```

The two tokenization lessons contain runnable examples. The remaining lesson files
are TODO placeholders to expand over time. Empty directories use `.gitkeep` so Git can track them.
Use `exercises/` for additional practice and `notes/` for study notes.
