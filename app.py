from flask import Flask, render_template, request
import openai, os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        name = request.form["name"]
        title = request.form["title"]
        result = generate_letter(name, title)
    return render_template("index.html", result=result)

def generate_letter(name, title):
    prompt = f"Write a short, professional cover letter for {name}, who is an aspiring {title}. Keep it friendly, confident, and concise."
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    app.run(debug=True)
