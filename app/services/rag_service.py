from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path
import numpy as np


class RAGService:

    def __init__(self):

        self.model = None
        self.documents = None
        self.embeddings = None

    def initialize(self):

        if self.model is not None:
            return

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        file_path = (
            Path(__file__).parent.parent
            / "data"
            / "support_docs.txt"
        )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            content = file.read()

        self.documents = [
            chunk.strip()
            for chunk in content.split("\n\n")
            if chunk.strip()
        ]

        self.embeddings = self.model.encode(
            self.documents,
            convert_to_numpy=True
        )

    def retrieve(
        self,
        query: str
    ):

        self.initialize()

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        top_indices = scores.argsort()[-2:][::-1]

        context = "\n\n".join(
            self.documents[i]
            for i in top_indices
        )

        return context


rag_service = RAGService()