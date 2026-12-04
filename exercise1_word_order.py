# Exercise 1: Word Order and Meaning

sentence1 = "The dog bites the man"
sentence2 = "The man bites the dog"

# Tokenization
tokens1 = sentence1.split()
tokens2 = sentence2.split()

# Vocabulary and token IDs
vocabulary = {
    "The": 1,
    "dog": 2,
    "bites": 3,
    "the": 4,
    "man": 5
}

# Generate token IDs
ids1 = [vocabulary[word] for word in tokens1]
ids2 = [vocabulary[word] for word in tokens2]

print("Sentence 1:", sentence1)
print("Tokens:", tokens1)
print("Token IDs:", ids1)

print("\nSentence 2:", sentence2)
print("Tokens:", tokens2)
print("Token IDs:", ids2)

print("\nConclusion:")
print("Word order changes sentence meaning.")
