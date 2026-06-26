
from PIL import Image

def ask_model(model, tokenizer, image_path, question):

    image = Image.open(image_path).convert("RGB")

    msgs = [{"role": "user", "content": [image, question]}]

    response = model.chat(
        image=image,
        msgs=msgs,
        tokenizer=tokenizer,
        sampling=True,
        temperature=0.7,
        stream=False
    )

    return response
