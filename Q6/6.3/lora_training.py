import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model, TaskType
from datasets import Dataset
import json

class LoRARAGTrainer:
    def __init__(self, model_name="microsoft/DialoGPT-small"):
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.tokenizer.pad_token = self.tokenizer.eos_token
        
        # Load base model
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # LoRA configuration
        self.lora_config = LoraConfig(
            task_type=TaskType.CAUSAL_LM,
            r=16,  # rank
            lora_alpha=32,
            lora_dropout=0.1,
            target_modules=["c_attn", "c_proj"]  # GPT-2 modules
        )
        
        # Apply LoRA
        self.model = get_peft_model(self.model, self.lora_config)
        
    def prepare_rag_data(self, contexts, questions, answers):
        """Prepare RAG training data"""
        data = []
        for context, question, answer in zip(contexts, questions, answers):
            # Format: Context + Question -> Answer
            prompt = f"Context: {context}\nQuestion: {question}\nAnswer: {answer}"
            data.append({"text": prompt})
        return Dataset.from_list(data)
    
    def tokenize_function(self, examples):
        """Tokenize training data"""
        return self.tokenizer(
            examples["text"],
            truncation=True,
            padding=True,
            max_length=512,
            return_tensors="pt"
        )
    
    def train(self, train_data, eval_data=None, epochs=3, batch_size=4):
        """Train LoRA model for RAG"""
        # Tokenize data
        train_dataset = train_data.map(self.tokenize_function, batched=True)
        eval_dataset = eval_data.map(self.tokenize_function, batched=True) if eval_data else None
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir="./lora_rag_model",
            num_train_epochs=epochs,
            per_device_train_batch_size=batch_size,
            per_device_eval_batch_size=batch_size,
            warmup_steps=100,
            weight_decay=0.01,
            logging_dir="./logs",
            logging_steps=10,
            evaluation_strategy="steps" if eval_dataset else "no",
            eval_steps=100 if eval_dataset else None,
            save_strategy="steps",
            save_steps=200,
        )
        
        # Create trainer
        trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=eval_dataset,
            tokenizer=self.tokenizer,
        )
        
        # Train
        trainer.train()
        
        # Save model
        trainer.save_model()
        self.tokenizer.save_pretrained("./lora_rag_model")
        
        return trainer
    
    def generate_response(self, context, question, max_length=100):
        """Generate response using fine-tuned model"""
        prompt = f"Context: {context}\nQuestion: {question}\nAnswer:"
        
        inputs = self.tokenizer(prompt, return_tensors="pt")
        
        with torch.no_grad():
            outputs = self.model.generate(
                inputs.input_ids,
                max_length=inputs.input_ids.shape[1] + max_length,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response.split("Answer:")[-1].strip()

# Example usage
if __name__ == "__main__":
    # Initialize trainer
    trainer = LoRARAGTrainer()
    
    # Sample RAG training data
    contexts = [
        "Apple Inc. is an American multinational technology company that specializes in consumer electronics, computer software, and online services.",
        "Machine learning is a subset of artificial intelligence that focuses on algorithms that can learn from data.",
        "The Python programming language was created by Guido van Rossum and first released in 1991."
    ]
    
    questions = [
        "What does Apple Inc. specialize in?",
        "What is machine learning?",
        "Who created Python and when?"
    ]
    
    answers = [
        "Apple specializes in consumer electronics, computer software, and online services.",
        "Machine learning is a subset of AI that focuses on algorithms learning from data.",
        "Python was created by Guido van Rossum and first released in 1991."
    ]
    
    # Prepare data
    train_data = trainer.prepare_rag_data(contexts, questions, answers)
    
    # Train model
    print("Starting LoRA training for RAG...")
    trainer.train(train_data, epochs=2, batch_size=2)
    print("Training completed!")
    
    # Test generation
    test_context = "The capital of France is Paris, a major European city known for its art and culture."
    test_question = "What is the capital of France?"
    
    response = trainer.generate_response(test_context, test_question)
    print(f"\nTest Generation:")
    print(f"Context: {test_context}")
    print(f"Question: {test_question}")
    print(f"Generated Answer: {response}")
