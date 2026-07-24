from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_blog():

    data = request.get_json()
    topic = data.get("topic")

    prompt = f"""
    Write a detailed blog on "{topic}".

    Format:
    1. Title
    2. Introduction
    3. Main Content
    4. Advantages
    5. Challenges
    6. Conclusion

    Use simple English.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    blog = response.choices[0].message.content

    return jsonify({
        "blog": blog
    })


if __name__ == "__main__":
    app.run(debug=True)