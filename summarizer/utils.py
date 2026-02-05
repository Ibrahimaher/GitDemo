from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch

model_name = "t5-large"
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def summarize_text(text):
    input_text = "summarize: " + text
    input_ids = tokenizer.encode(input_text, return_tensors="pt")

    if torch.cuda.is_available():
        input_ids = input_ids.cuda()

    summary_ids = model.generate(input_ids, num_beams=4, max_length=150, min_length=40, length_penalty=2.0, early_stopping=True)
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)

    return summary
