from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq
import os


load_dotenv()


app = Flask(__name__)


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/generate", methods=["POST"])
def generate_blog():

    data = request.get_json()

    topic = data.get("topic")


    if not topic:
        return jsonify({
            "error":"Please enter a topic"
        })


    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"user",
                "content":f"""
Create a professional blog about:

{topic}

Include:
1. Catchy title
2. Introduction
3. Main headings
4. Detailed explanation
5. Conclusion

Make it engaging and SEO friendly.
"""
            }
        ]

    )


    blog = response.choices[0].message.content


    return jsonify({
        "blog":blog
    })



if __name__=="__main__":
    app.run(debug=True)