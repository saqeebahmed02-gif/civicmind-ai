from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai
import os
import traceback

# Load .env
load_dotenv()

print("API KEY:", os.getenv("GEMINI_API_KEY"))

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Model
model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return {"message": "Backend Running"}

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        print("Incoming data:", data)

        user_message = data.get("message", "")

        print("User:", user_message)

        response = model.generate_content(user_message)

        print("Gemini response:", response)

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        print("\n=========== FULL ERROR ===========")
        traceback.print_exc()
        print("==================================\n")

        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000, use_reloader=False)