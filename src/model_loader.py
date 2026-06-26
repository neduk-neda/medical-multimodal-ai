
from transformers import AutoModel, AutoTokenizer

MODEL_ID = "ContactDoctor/Bio-Medical-MultiModal-Llama-3-8B-V1"

def load_model():
    model = AutoModel.from_pretrained(MODEL_ID, trust_remote_code=True)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, trust_remote_code=True)
    return model, tokenizer
