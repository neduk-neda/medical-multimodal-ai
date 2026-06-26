
from src.model_loader import load_model
from src.inference import ask_model

# Load model
model, tokenizer = load_model()

# Example inputs
image_path = "test.jpg"
question = "Describe the medical image and possible abnormalities."

# Run inference
result = ask_model(model, tokenizer, image_path, question)

print(result)
