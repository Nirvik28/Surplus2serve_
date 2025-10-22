from flask import Blueprint, request, jsonify
import openai
import os
from dotenv import load_dotenv
load_dotenv()

print("OpenAI version in use:", openai.__version__)
bp = Blueprint('chat', __name__)


# Always reload OpenAI key on each function call (for dev, to avoid env load errors)
def get_openai_key():
    key = os.getenv("OPENAI_API_KEY")
    print("Loaded OpenAI API key (last 5 chars):", key[-5:] if key else "None")
    return key

@bp.route('/ask', methods=['POST'])
def ask():
    openai.api_key = get_openai_key()  # Explicitly set here for reliability

    data = request.get_json()
    user_message = data.get('message', '')
    if not user_message:
        return jsonify({'answer': 'Please enter a question.'})

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are the helpful Surplus2Serve assistant."},
                {"role": "user", "content": user_message}
            ]
        )
        answer = response.choices[0].message.content.strip()
        print("ChatGPT response:", answer)
        return jsonify({'answer': answer})
    except Exception as e:
        print("Chatbot API error:", e)
        return jsonify({'answer': f"Sorry, chatbot API error: {str(e)}"})
