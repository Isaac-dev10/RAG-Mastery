from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# print("Model architecture:")
# print(model)

# print("\nTokenizer:")
# print(model.tokenizer)

# print("\nEmbedding dimension:")
# print(model.get_embedding_dimension())

sentence = "Python is a programming language."

# tokens = model.tokenizer(
#     sentence,
#     return_tensors="pt"
# )

# print("\nToken IDs:")
# print(tokens["input_ids"])

# print("\nToken attention mask:")
# print(tokens["attention_mask"])

# print("\nTokenized words:")
# print(
#     model.tokenizer.convert_ids_to_tokens(
#         tokens["input_ids"][0]
#     )
# )


tokens = model.tokenizer.tokenize(sentence)

token_ids = model.tokenizer.convert_tokens_to_ids(tokens)

print("Tokens:", tokens)
print("Token IDs:", token_ids)
embedding = model.encode(
    sentence,
    convert_to_numpy=True
)

print("Embedding shape:", embedding.shape)
print("First 10 values:", embedding[:10])
sentences = [
    "Python is a programming language.",
    "Python is used for software development.",
    "I like eating pizza."
]

embeddings = model.encode(
    sentences,
    convert_to_numpy=True,
    normalize_embeddings=True
)

print("Embeddings shape:", embeddings.shape)