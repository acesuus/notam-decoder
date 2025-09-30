from flask import Flask, render_template, request
from transformers import BartForConditionalGeneration, BartTokenizer

app = Flask(__name__)

# Load fine-tuned model once
model_dir = "./bart-notam"
tokenizer = BartTokenizer.from_pretrained(model_dir)
model = BartForConditionalGeneration.from_pretrained(model_dir)

def decode_notam(notam_text):
    inputs = tokenizer([notam_text], max_length=256, truncation=True, return_tensors="pt")
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=256,
        num_beams=4,
        early_stopping=True
    )
    decoded_text = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return decoded_text

@app.route("/", methods=["GET", "POST"])
def index():
    decoded = ""
    if request.method == "POST":
        notam_input = request.form.get("notam_input")
        if notam_input:
            decoded = decode_notam(notam_input)
    return render_template("index.html", decoded_text=decoded)

if __name__ == "__main__":
    app.run(debug=True)
