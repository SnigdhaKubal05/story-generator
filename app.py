from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

#Load model once  
generator = pipeline("text-generation", model="gpt2")

@app.route("/", methods=["GET", "POST"])
def home():
    output = ""

    if request.method == "POST":
        topic = request.form["topic"]

        prompt = f"Topic is {topic}, "

        result = generator(
            prompt,
            max_length=50,
            temperature=0.7,
            num_return_sequences=1
        )

        output = result[0]['generated_text']

    return render_template("index.html", output=output)

if __name__ == "__main__":
    app.run(debug=True)