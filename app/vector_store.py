import faiss
import numpy as np

class VectorStore:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)
        self.resume_names = []

    def add_vectors(self, vectors, names):

        vectors = np.array(vectors).astype("float32")

        self.index.add(vectors)

        self.resume_names.extend(names)

    def search(self, query_vector, k=5):

        query_vector = np.array([query_vector]).astype("float32")

        distances, indices = self.index.search(query_vector, k)

        results = []

        for i, idx in enumerate(indices[0]):
            results.append({
                "resume": self.resume_names[idx],
                "distance": float(distances[0][i])
            })

        return results