# LoRA RAG Fine-tuning

Minimal LoRA fine-tuning for retrieval-augmented generation.

## Features

- LoRA configuration for efficient fine-tuning
- RAG-specific training data preparation
- Training loop with evaluation
- Response generation for RAG tasks

## Usage

```bash
pip install -r requirements.txt
python lora_training.py
```

## API

```python
trainer = LoRARAGTrainer()
train_data = trainer.prepare_rag_data(contexts, questions, answers)
trainer.train(train_data)
response = trainer.generate_response(context, question)
```
