from flask import Flask, render_template, request, jsonify
import os
import pyttsx3
import fitz
import docx

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
AUDIO_FOLDER = "audio"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

def extract_text(file_path):
    text = []
    if file_path.endswith(".pdf"):
        doc = fitz.open(file_path)
        for page_num, page in enumerate(doc):
            text.append({
                "page": page_num + 1,
                "content": page.get_text()
            })

    elif file_path.endswith(".docx"):
        document = docx.Document(file_path)
        text.append({
            "page": 1,
            "content": "\n".join([p.text for p in document.paragraphs])
        })

    elif file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            text.append({
                "page": 1,
                "content": f.read()
            })

    return text

def text_to_speech(text, audio_path, rate=180):
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    engine.save_to_file(text, audio_path)
    engine.runAndWait()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["document"]
    rate = int(request.form.get("speed", 180))

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    audio_path = os.path.join(AUDIO_FOLDER, "output.mp3")

    file.save(file_path)

    pages = extract_text(file_path)
    full_text = "\n".join([p["content"] for p in pages])

    text_to_speech(full_text, audio_path, rate)

    return jsonify({
        "pages": pages,
        "audio": "/audio/output.mp3"
    })

@app.route("/audio/<filename>")
def audio(filename):
    return app.send_static_file(f"../audio/{filename}")

if __name__ == "__main__":
    app.run(debug=True)
