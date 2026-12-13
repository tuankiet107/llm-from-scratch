tokens = [
    "react",
    "python",
    "react",
    "ai",
    "python",
    "react"
]

counts = {}

for token in tokens:
    counts[token] = counts.get(token, 0) + 1

print(counts)
