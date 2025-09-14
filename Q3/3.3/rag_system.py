import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
from typing import List, Dict, Any

class MinimalRAGSystem:
    def __init__(self):
        self.dense_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.sparse_vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.documents = []
        self.metadata = []
        self.dense_embeddings = None
        self.sparse_embeddings = None
        
    def add_documents(self, texts: List[str], metadata: List[Dict] = None):
        """Add documents with metadata"""
        self.documents.extend(texts)
        self.metadata.extend(metadata or [{}] * len(texts))
        
        # Generate embeddings
        self.dense_embeddings = self.dense_model.encode(texts)
        self.sparse_embeddings = self.sparse_vectorizer.fit_transform(texts)
    
    def search(self, query: str, top_k: int = 5, metadata_filter: Dict = None, 
               dense_weight: float = 0.7, sparse_weight: float = 0.3):
        """Hybrid search with metadata filtering"""
        # Generate query embeddings
        query_dense = self.dense_model.encode([query])
        query_sparse = self.sparse_vectorizer.transform([query])
        
        # Calculate similarities
        dense_scores = cosine_similarity(query_dense, self.dense_embeddings)[0]
        sparse_scores = cosine_similarity(query_sparse, self.sparse_embeddings)[0]
        
        # Combine scores
        hybrid_scores = dense_weight * dense_scores + sparse_weight * sparse_scores
        
        # Apply metadata filtering
        if metadata_filter:
            filtered_indices = []
            for i, meta in enumerate(self.metadata):
                if all(meta.get(k) == v for k, v in metadata_filter.items()):
                    filtered_indices.append(i)
            hybrid_scores = np.array([hybrid_scores[i] if i in filtered_indices else 0 for i in range(len(hybrid_scores))])
        
        # Get top results
        top_indices = np.argsort(hybrid_scores)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            if hybrid_scores[idx] > 0:
                results.append({
                    'document': self.documents[idx],
                    'metadata': self.metadata[idx],
                    'score': float(hybrid_scores[idx]),
                    'dense_score': float(dense_scores[idx]),
                    'sparse_score': float(sparse_scores[idx])
                })
        
        return results

# Example usage
if __name__ == "__main__":
    rag = MinimalRAGSystem()
    
    # Sample documents with metadata
    documents = [
        "Apple Inc. reported record quarterly revenue of $123.9 billion in Q4 2023.",
        "Microsoft's cloud services division saw 25% growth in the same quarter.",
        "Tesla delivered 484,507 vehicles in Q4 2023, exceeding expectations.",
        "Google's AI research team published breakthrough results in machine learning.",
        "Amazon Web Services announced new data centers in Europe and Asia."
    ]
    
    metadata = [
        {"company": "Apple", "date": "2023-Q4", "type": "earnings"},
        {"company": "Microsoft", "date": "2023-Q4", "type": "earnings"},
        {"company": "Tesla", "date": "2023-Q4", "type": "deliveries"},
        {"company": "Google", "date": "2023-Q4", "type": "research"},
        {"company": "Amazon", "date": "2023-Q4", "type": "infrastructure"}
    ]
    
    # Add documents
    rag.add_documents(documents, metadata)
    
    # Search examples
    print("=== Basic Search ===")
    results = rag.search("revenue growth")
    for r in results:
        print(f"Score: {r['score']:.3f} | {r['document']}")
    
    print("\n=== Filtered Search (Apple only) ===")
    results = rag.search("revenue", metadata_filter={"company": "Apple"})
    for r in results:
        print(f"Score: {r['score']:.3f} | {r['document']}")
    
    print("\n=== Filtered Search (Q4 2023) ===")
    results = rag.search("quarterly results", metadata_filter={"date": "2023-Q4"})
    for r in results:
        print(f"Score: {r['score']:.3f} | {r['document']}")
