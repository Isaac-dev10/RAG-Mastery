from sentence_transformers import SentenceTransformer
import numpy as np 

# model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
class EmbeddingGenerator:
    def __init__(
        self,
        # model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
        model_name: str = "sentence-transformers/all-mpnet-base-v2"
    ):
        self.model = SentenceTransformer(model_name)
    def generate( self, 
        texts: list[str]
        ) -> np.ndarray:

            embeddings = self.model.encode(
                texts,
                normalize_embeddings=True,
                convert_to_numpy=True
            )
            return embeddings

if __name__ == "__main__":

    generator = EmbeddingGenerator()

    sentences = [
        "Python is a programming language.",
        "SQL Server is a relational database.",
        "JWT is used for authentication."
    ]

    embeddings = generator.generate(sentences)

    print("Embeddings shape:", embeddings.shape)

    for index, embedding in enumerate(embeddings):
        print(f"\nSentence {index + 1}")
        print("Vector dimensions:", len(embedding))
        print("First 5 values:", embedding[:5])