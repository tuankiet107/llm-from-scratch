tokens = [
    "developer",
    "ai",
    "python",
    "developer",
    "react",
    "ai",
    "coding"
]

# Remove duplicates and sort tokens.
unique_tokens = sorted(set(tokens))
print(unique_tokens)

# Build vocabulary.
vocab = {}
for i, token in enumerate(unique_tokens):
    vocab[token] = i

print(vocab)
