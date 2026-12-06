
from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from gtts import gTTS
from io import BytesIO

app = Flask(__name__)
CORS(app)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "message": "Backend is running!"
    })

@app.route("/api/tts", methods=["POST"])
def text_to_speech():
    data = request.get_json()
    text = data.get("text", "").strip() if data else ""
    language = data.get("language", "en") if data else "en"

    languages = ["en", "hi", "mr"]

    if not text:
        return jsonify({"error": "Please enter some text"}), 400

    if language not in languages:
        return jsonify({"error": "Unsupported language"}), 400

    try:
        audio = gTTS(text=text, lang=language)
        audio_file = BytesIO()
        audio.write_to_fp(audio_file)
        audio_file.seek(0)

        return send_file(
            audio_file,
            mimetype="audio/mpeg",
            download_name="speech.mp3"
        )

    except Exception as error:
        return jsonify({"error": str(error)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
