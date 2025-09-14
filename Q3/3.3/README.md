# Minimal RAG System

A minimal RAG retrieval system with hybrid search and metadata filtering.

## Features

- Vector embeddings generation (dense)
- TF-IDF sparse retrieval
- Hybrid search combining both methods
- Metadata filtering
- Result reranking by relevance

## Usage

```bash
pip install -r requirements.txt
python rag_system.py
```

## API

```python
rag = MinimalRAGSystem()
rag.add_documents(texts, metadata)
results = rag.search(query, top_k=5, metadata_filter={})
```
