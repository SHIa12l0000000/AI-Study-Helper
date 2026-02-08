from flask import Flask, render_template, request, jsonify, session
from google import genai
from PIL import Image
import os
import io

app = Flask(__name__)
app.secret_key = "study_helper_secret"

# 🔑 API KEY (put your key here OR use env variable)
API_KEY = os.getenv("GEMINI_API_KEY") or "AIzaSyCtfj-91x4FZMuIuKo5YLo1IgyVhPPFz-w"

client = genai.Client(api_key=API_KEY)


def build_prompt(text, mode, level):
    if mode == "quiz":
        return f"""
You are an AI tutor.

Create ONE quiz question only.

Difficulty: {level}

Rules:
- Question must be MCQ
- Provide 4 options labeled A, B, C, D
- Clearly mention correct answer
- Explain why the answer is correct
- Use plain text only
- No **, no markdown

Study material:
{text}
"""
    else:
        return f"""
You are an AI tutor.

Explain this clearly for a {level} student.

Rules:
- Plain text only
- No markdown
- Simple explanation

Topic:
{text}
"""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    text = request.form.get("text", "")
    mode = request.form.get("mode")
    level = request.form.get("level")
    image = request.files.get("image")

    contents = [build_prompt(text, mode, level)]

    if image:
        img = Image.open(image)
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        contents.append({
            "mime_type": "image/png",
            "data": buffer.getvalue()
        })

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=contents
    )

    return jsonify({"result": response.text})


if __name__ == "__main__":
    app.run(debug=True)
