# Applied AI Scientist Interview - Candidate Response Form
## RAG System Enhancement & Integration

**Position**: Applied AI Scientist (Full-Stack RAG Specialist)   
**Required Skills**: RAG/LLM expertise, Python, TypeScript/React, PostgreSQL/Vector DBs, System Architecture

---

## Scoring Overview

**Total Points**: 210 points

| Section | Points | Focus Area |
|---------|--------|------------|
| Section 1: RAG System & LLM Expertise | 30 | Core RAG knowledge and optimization |
| Section 2: System Architecture & Integration | 25 | API design and scalability |
| Section 3: Full-Stack Implementation | 35 | Practical coding skills |
| Section 4: Problem-Solving & Optimization | 20 | Debugging and performance |
| Section 5: System Thinking & Architecture | 15 | Advanced architecture concepts |
| Section 6: LLM Fine-tuning for RAG | 25 | Fine-tuning strategies and deployment |
| Section 7: Legacy System Integration | 25 | Working with existing code |
| Section 8: API Development | 20 | Frontend/backend integration |
| Section 9: Time Management | 15 | Project planning and delivery |
| Section 10: Cost Optimization | 10 | Practical cost reduction |
| Section 11: Practical Scenarios | 10 | Real-world problem solving |

---

## Instructions for Candidates

1. **DO NOT edit this README file directly** - it is the assessment template
2. Create a new file named `AI_SCIENTIST_INTERVIEW_CANDIDATE_RESPONSE_[YourName].md` for your written responses (copy this template as a starting point)
3. Provide thoughtful, detailed responses to each question in your response file
4. For coding questions, create separate script files in the repository. You may organize the repository structure as you see fit
5. Include code examples in your response file where relevant, and reference your script files when applicable
6. Use markdown formatting in your response file for better readability (e.g., code blocks, headers, lists)
7. There is a strict 6 hour time limit for this assessment
8. Submit everything via GitHub by committing to your repository
9. Focus on demonstrating your practical experience and problem-solving approach

---

## Candidate Information

**Name**: Mohiboddin Shaikh
**Email**: mohibs2001@gmail.com  
**GitHub**: Mohibddin   
**Date of Submission**: 14th Sep 2025

---

## Section 1: RAG System & LLM Expertise (30 points)

### Q1.1: Walk me through how you would design a production RAG system from scratch for financial document analysis. (8 points)

**Your Answer**:
```
The production RAG system includes designing Core System Achitecture, Security and Traceability, Deployment.

System Architecture
- Data Collection and Preprocessing
- Knowledge Base (Indexing & Storage)
- Retrieval Engine (Late or early Interaction)
- Generation Layer (fine-tuned LLM)

Security and Traceability
- Capturing the access, retrieval logs 
- End-to-End Encryption to prtect financial data
- RBAC: implemented using LDAP and Open ID to have strict control on who can access data and modify index.

Deployment
- Using Kubernetes for deploying implementing the high-availability and robust failover
- Monitoring and Automated alert to detect failover of services. 
- Regularly updating indices with data.


```

---

### Q1.2: You inherit a RAG system with poor retrieval quality. How would you diagnose and improve it? (8 points)

**Your Answer**:
```
Firstly we need to diagnos the Isuue
- Comparing the top k results with groud truth for a given query to find cases which are giving poor quality retrieval
- Check if Knowledge base is outdated, or have poor quality source data
- Enhancing Chunking and pre processing strategy, some times chunking can lead to loss of semantic imformation of the document
- Some evaluation metrics is also faulty.

Improvement:
- Optimize to keep semantically similar chunks together
- Implementing Hybrid retrieval technique (dense + sparse)
- Fine tuning rankers and embedding models on domain spefic finanical data.
- Implementing RLHF techniques to refine the retrievals

```

---

### Q1.3: Explain your approach to optimizing LLM costs while maintaining quality in a RAG system. (7 points)

**Your Answer**:
```
Having to the point and specific prompt can help us in reducing the generation of the unnecesary tokens from the LLM. 

Running LLMs locally can help to reduce the money spend to use the API

```

---

### Q1.4: How would you implement entity extraction and relationship mapping in a document processing pipeline? (7 points)

**Your Answer**:
```
Convert documents PDF, HTML to plain text, preserving sentence and paragraph boundaries.

Use a Named Entity Recognition (NER) models such as simple transformer based models to extract entities such as Person, Organization, etc.

For a given sentence, pass entity pairs to a relationship extraction model. This models can be rule-based, or neural network based (e.g., fine-tuned transformer, joint NER-RE models).


```

---

## Section 2: System Architecture & Integration (25 points)

### Q2.1: Design an API architecture to connect a Python-based backend with a Next.js frontend for a data processing system. (9 points)

**Your Answer**:
```
The way to connect a Python backend Flask with a Next.js frontend is to use a REST API. The Python backend handles the data and provides specific URLs (endpoints). The Next.js frontend gets data by calling these URLs and can also send requests to these End points.


//Flask Endpoint:

@app.post("/api/process")
async def process_data(data: DataInput):
    # Example processing
    result = {"processed": data.text.upper()}
    return result
------------------------------------------------
//pages/api/process.js (Next.js API Route)
export default async function handler(req, res) {
  // Proxy request to Python backend
  const backendResponse = await fetch('http://localhost:8000/api/process', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req.body),
  });
  const data = await backendResponse.json();
  res.status(backendResponse.status).json(data);
}

```

---

### Q2.2: **[CODING QUESTION]** Implement a system for handling long-running data processing tasks in a web application. (8 points)

Implement a complete job queue system that includes:
- Task queue setup using Celery, Redis Queue, or similar
- Background worker implementation
- Progress tracking and status updates
- Error handling and retry logic
- REST API endpoints for job submission and status checking
- Example long-running task (e.g., processing large dataset, generating reports)

**Your Answer**:
```python
# IMPORTANT: Create a separate .py file for this implementation
# Provide your complete working code in the script file
# Include:
# 1. Queue configuration and setup
# 2. Worker implementation
# 3. Task definitions with progress tracking
# 4. API endpoints for job management
# 5. Error handling and retry mechanisms
# 6. Example usage and testing

The answer is in ./Q2/2.2 folder
```

---

### Q2.3: Describe your approach to implementing vector similarity search at scale. (8 points)

**Your Answer**:
```
Use Approximate Nearest Neighbor (ANN) indexing algorithms (like HNSW, ANNOY, FAISS) that reduces some accuracy but increases search speed.

Partition or shard vector data across multiple nodes to share indexing and query workload

```

---

## Section 3: Full-Stack Implementation (25 points)

### Q3.1: **[CODING QUESTION]** Implement a React component that displays real-time processing status for multiple concurrent jobs. (10 points)

**Your Answer**:
```typescript
// IMPORTANT: Create a separate .tsx or .ts file for this implementation
// Provide your complete working code in the script file

// The answer is in ./Q3/3.1 folder
```

---

### Q3.2: **[CODING QUESTION]** Write a Python function for intelligent document chunking that preserves context. (10 points)

**Your Answer**:
```python
# IMPORTANT: Create a separate .py file for this implementation
# Provide your complete working code in the script file

intelligent_chunker.py inside the folder ./Q3/3.2 have the implementation 

Strict document chunking:
- No broken words
- Overlap in words
- If a chunk exceeds max length, drop words from the start until it fits

```

---

### Q3.3: **[CODING QUESTION]** Implement a Python-based RAG retrieval system with hybrid search and metadata filtering. (15 points)

Create a RAG retrieval system that includes:
- Vector embeddings generation and storage
- Hybrid search combining dense and sparse retrieval  
- Metadata filtering capabilities (company, date, document type)
- Result reranking based on relevance
- Efficient batch processing for document ingestion

**Your Answer**:
```python
# IMPORTANT: Create a separate .py file for this implementation
# Provide your complete working code in the script file
# Include:
# 1. Document ingestion and embedding generation
# 2. Vector store setup (you may use any vector database)
# 3. Hybrid search implementation
# 4. Metadata filtering logic
# 5. Reranking mechanism
# 6. Example usage with sample queries

# The answer is in ./Q3/3.3 folder
```

---

## Section 4: Problem-Solving & Optimization (20 points)

### Q4.1: A RAG system is returning inconsistent results for the same query. How would you debug this? (7 points)

**Your Answer**:
```
- The retrieval system should give the same results for the same question. If it uses approximate search, it might be random—check if you can make it fixed.

- Make sure the same question always creates the same vector. If the vector changes each time, the model might be non-deterministic.

- Language models can be random. To get consistent answers, set the temperature to 0 or use fixed decoding.
```

---

### Q4.2: Design a solution to reduce the latency of your RAG system from 10 seconds to under 2 seconds. (7 points)

**Your Answer**:
```
Fetch fewer, better results: Improve search quality to get fewer but more relevant chunks, so the LLM has less to process.

Cache frequent queries: Save results for common questions to avoid repeating work.

Use faster models: Choose models that use efficient methods like flash attention or KV caching.

Use smaller models: Pick lighter models (like GPT-3.5) or optimized local models to speed things up.

Batch queries: Group multiple queries together to process them faster using GPUs or CPUs.
```

---

### Q4.3: How would you evaluate and improve the quality of a RAG system in production? (6 points)

**Your Answer**:
```
Evaluation:

Retrieval metrics: Use Recall@k, Precision@k, and MRR to check how well documents are retrieved.

Generation metrics: Use ROUGE, BLEU, factual checks, and human reviews for quality.

Business goals: Measure accuracy, user happiness, and task success.

Track performance: Use test datasets or fake queries with known answers to monitor retrieval and generation accuracy.

Use tools: Try tools like RAGAS or DeepEval to analyze results in detail.


Improvements:

Fine-tune embedding models for your topic and keep the index updated.

Use better search methods (like mixing keyword and vector search, or re-ranking results).

Train the model with human feedback (RLHF).

Detect changes in your data and adjust the system when needed.

```

---

## Section 5: System Thinking & Architecture (15 points)

### Q5.1: How would you architect a multi-tenant RAG system? (5 points)

**Your Answer**:
```
Use separate indexes or names in the vector database to keep each tenant’s documents apart.

Add strong login and permission controls so each tenant only sees their own data.

Use containers or Kubernetes namespaces to keep tenant processes separate and avoid conflicts.

Allow plugins or settings that can be turned on per tenant, like support for knowledge graphs, tables, or time series data.

```

---

### Q5.2: Describe your approach to handling multilingual documents in a RAG system. (5 points)

**Your Answer**:
```
Right now, the best approach for RAG systems is to translate documents and queries into English, then use an English knowledge base for retrieval and generation.

```

---

### Q5.3: How would you implement incremental learning in a production RAG system? (5 points)

**Your Answer**:
```
Update indexes and models step by step using A/B testing.

Use canary releases to test changes with a small group of users before updating everyone.

Add new document data to the vector database little by little without rebuilding everything. Use databases like FAISS or Milvus that let you add or remove data easily.

If needed, fine-tune the model with small new data sets instead of training it all over again.

Use fast tuning methods like LoRA or Adapter Layers to update models quickly without changing everything.


```

---

## Section 6: LLM Fine-tuning for RAG (25 points)

### Q6.1: Design a fine-tuning strategy to improve a RAG system's response quality for domain-specific documents. (8 points)

**Your Answer**:
```

### Training Approach
***Embedding Model Fine-Tuning:
- Fine-tune the dense retriever (embedding model) on domain-specific relevance pairs using contrastive loss (e.g., triplet loss, in-batch negatives) to improve retrieval accuracy.
- Include hard negative mining from domain corpus to challenge the model.

***Generation Model Fine-Tuning:
- Fine-tune the LLM (generator) on domain-specific QA pairs or summarization tasks to improve factuality and domain knowledge.
 
### Evaluation Metrics
- Retrieval Metrics: Recall@k, Precision@k, Mean Reciprocal Rank (MRR), Normalized Discounted Cumulative Gain (NDCG) on domain queries.
- Generation Metrics: ROUGE, BLEU for textual similarity; factual consistency metrics; human evaluation for relevance and correctness.

```

---

### Q6.2: You need to reduce inference costs by 70% while maintaining RAG quality. How would you use model distillation? (9 points)

**Your Answer**:
```
[Please provide your response here, including teacher-student architecture and distillation process]
```

---

### Q6.3: **[CODING QUESTION]** Implement a training loop for fine-tuning an LLM with LoRA for better retrieval-augmented generation. (8 points)

**Your Answer**:
```python
# IMPORTANT: Create a separate .py file for this implementation
# Provide your complete working code in the script file
# Include LoRA configuration and training logic

Implemented in the folder ./Q6/6.3
```

---

## Section 7: Legacy System Integration & Refactoring (25 points)

### Q7.1: You're given a working Python RAG system with 15,000 lines of code. How do you approach understanding and improving it without breaking it? (9 points)

**Your Answer**:
```

### Run and Test the System:
- Run end-to-end system with sample inputs to observe behavior and output.
- Use logging and debug points to trace executed code paths.

### Incremental Comprehension and Refactoring:
- Start with critical code paths affecting key functionality; read code and add inline comments.
- Refactor small, isolated components to improve readability (rename variables, extract functions) without changing logic.

```

---

### Q7.2: How would you add incremental processing to an existing batch processing system? (8 points)

**Your Answer**:
```
[Please provide your response here, including code examples if relevant]
```

---

### Q7.3: **[CODING QUESTION]** Refactor a legacy system with hardcoded parameters for proper configurability. (8 points)

Given the following sample code with multiple hardcoded values, refactor it to use proper configuration management:

```python
# SAMPLE LEGACY CODE TO REFACTOR:
class DataProcessor:
    def __init__(self):
        self.db_host = "localhost"
        self.db_port = 5432
        self.db_name = "production_db"
        self.api_key = "sk-1234567890abcdef"
        self.max_retries = 3
        self.timeout = 30
        self.batch_size = 100
        
    def process_data(self, data):
        url = "https://api.example.com/v1/process"
        headers = {"Authorization": "Bearer sk-1234567890abcdef"}
        
        if len(data) > 100:  # hardcoded batch size
            raise ValueError("Batch too large")
            
        for i in range(3):  # hardcoded retry count
            try:
                response = requests.post(url, json=data, timeout=30)
                if response.status_code == 200:
                    return response.json()
            except:
                time.sleep(5)  # hardcoded wait time
        
        return None
```

Refactor this code with:
- Environment variables for sensitive data
- Configuration files (YAML/JSON/TOML)
- Configuration classes with validation
- Dependency injection patterns
- Default values with overrides
- Configuration hot-reloading capability

**Your Answer**:
```python
# IMPORTANT: Create a separate .py file for this implementation
# Provide your complete refactored code in the script file
# Include:
# 1. Configuration management setup
# 2. Environment variable handling
# 3. Config file parsing
# 4. Refactored classes with dependency injection
# 5. Validation and error handling
# 6. Example usage showing configuration flexibility

the code is in the folder ./Q7/7.3
```

---

## Section 8: API Development & Frontend Integration (20 points)

### Q8.1: **[CODING QUESTION]** Design and implement a REST API endpoint that triggers a long-running RAG evaluation and provides real-time updates to a React frontend. (12 points)

**Your Answer**:
```python
# IMPORTANT: Create separate files for backend and frontend implementations
# Provide your complete backend implementation in a .py file
```

```typescript
// Provide your complete frontend implementation in a .tsx or .ts file
```

---

### Q8.2: How would you handle authentication and authorization between the Python backend and Next.js frontend? (8 points)

**Your Answer**:
```

We can implement the Authentication system from scratch, but it is convinient to use the existing authentication and authorization Tools, such as Ldap Open ID. Hence I'll go with that.
If user is loged in using above protocol we can save the JWT token in the python backed and the login decorator can be used on restricted endpoint of python app.  

```

---

## Section 9: Time Management & Delivery (15 points)

### Q9.1: You have 3 months to integrate a Python RAG system with a Next.js frontend. Create a realistic timeline with milestones. (8 points)

**Your Answer**:
```
Month 1: Set up Python backend (RAG pipeline, vector DB, API).
Month 2: Build Next.js frontend, connect to backend, basic query flow.
Month 3: Add auth, error handling, testing, and polish for demo.

```

---

### Q9.2: What would you deliver in the first 2 weeks to demonstrate progress? (7 points)

**Your Answer**:
```
A basic design: 
Deliver working Python API that answers from docs + simple Next.js page that calls it.

```

---

## Section 10: Cost Optimization & Performance (10 points)

### Q10.1: An existing RAG system costs $500/day in API calls. How do you reduce this by 80% without significant quality loss? (10 points)

**Your Answer**:
```
Use smaller local model for embedding, cache results, batch queries, and only call API when needed
```

---

## Section 11: Practical Scenario Questions (10 points)

### Q11.1: Production Incident Scenario (5 points)
"It's Friday 4 PM. The RAG system in production is returning empty results for all queries. You have 1 hour before the CEO demos it to investors. What do you do?"

**Your Answer**:
```
Check logs quickly, restart service if stuck, switch to backup index.
If nothing works, only run the front end and show the answers from external APIs.
Inform CEO about this issue before demo.
```

---

### Q11.2: Technical Debt Scenario (5 points)
"The existing system works but has: no tests, no documentation, hardcoded values everywhere, and 500-line functions. You need to add a new feature. How do you proceed?"

**Your Answer**:
```
Add small feature in clean new function, keep it separate.
At same time, start adding simple tests and configs to reduce technical dept later.

```

---

## Submission Checklist

Before submitting, please ensure:
- [ ] All questions have been answered
- [ ] Code examples are properly formatted
- [ ] Scripts are properly formatted and organised in the repository
- [ ] Contact information is complete
- [ ] File is saved as `AI_SCIENTIST_INTERVIEW_CANDIDATE_RESPONSE_[YourName].md`
- [ ] Committed to your GitHub repository

---

*Thank you for taking the time to complete this interview assessment. We look forward to reviewing your responses and discussing them further in the next stage of the interview process.*
