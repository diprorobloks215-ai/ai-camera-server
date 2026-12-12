import os
from flask import Flask, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024 

# Твой ключ вставлен напрямую
API_KEY = "AQ.Ab8RN6K_D03Qvp5AcZtQSmTyvVNYnogi9XqhJbLfb0F_Dv2EjQ" 
client = genai.Client(api_key=API_KEY)

@app.route('/upload', methods=['POST'])
def upload():
    try:
        image_data = request.get_data()
        if not image_data or len(image_data) < 100: return jsonify({"text": "Пустое фото"}), 400
        if not image_data.startswith(b'\xff\xd8'): return jsonify({"text": "Не JPEG"}), 400

        prompt = "Реши задачу на фото. Напиши только ответ, коротко и по делу, без markdown."
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[ types.Part.from_bytes(data=image_data, mime_type='image/jpeg'), prompt ]
        )
        return jsonify({"text": response.text.strip() if response.text else "Нет текста"})
    except Exception as e:
        return jsonify({"text": f"Ошибка: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)), threaded=True)
