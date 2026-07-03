from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
import base64

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    # 1. Resolve API Key
    # Accept from client header first, then env variable, then default fallback
    api_key = request.headers.get("X-Gemini-API-Key")
    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")
    if not api_key and os.path.exists(".env"):
        try:
            with open(".env", "r") as f:
                for line in f:
                    if line.strip().startswith("GEMINI_API_KEY="):
                        api_key = line.strip().split("=", 1)[1].strip().strip('"').strip("'")
                        break
        except Exception:
            pass
            
    if not api_key or api_key == "YOUR_GEMINI_API_KEY" or api_key.strip() == "":
        return jsonify({
            "reply": "Error: Gemini API key is missing. Please set the GEMINI_API_KEY environment variable on the server or provide it in the chat settings."
        }), 400

    # Configure API
    genai.configure(api_key=api_key)

    # 2. Extract parameters from the request
    data = request.json or {}
    msg = data.get("message", "")
    model_name = data.get("model", "gemini-2.5-flash")
    system_instruction = data.get("system_instruction", None)
    temperature = data.get("temperature", None)
    image_data = data.get("image_data", None)
    image_mime = data.get("image_mime", None)

    if not model_name:
        model_name = "gemini-2.5-flash"

    # Configure generation parameters
    generation_config = {}
    if temperature is not None:
        try:
            generation_config["temperature"] = float(temperature)
        except ValueError:
            pass

    try:
        # Create model instance with system instructions if provided
        model = genai.GenerativeModel(
            model_name=model_name,
            system_instruction=system_instruction if system_instruction and system_instruction.strip() else None,
            generation_config=generation_config
        )

        # Handle image input if provided
        if image_data:
            # Handle base64 parsing and format stripping
            if "," in image_data:
                header, base64_str = image_data.split(",", 1)
                if not image_mime and "image/" in header:
                    parts = header.split(";")
                    if len(parts) > 0:
                        image_mime = parts[0].replace("data:", "")
            else:
                base64_str = image_data

            try:
                raw_bytes = base64.b64decode(base64_str)
                image_part = {
                    "mime_type": image_mime or "image/jpeg",
                    "data": raw_bytes
                }
                # Gemini accepts a list of parts, e.g. [image, text]
                contents = [image_part, msg] if msg else [image_part]
            except Exception as e:
                return jsonify({"reply": f"Error decoding image: {str(e)}"}), 400
        else:
            if not msg or not msg.strip():
                return jsonify({"reply": "Error: Empty message."}), 400
            contents = msg

        # Generate response
        response = model.generate_content(contents)
        
        # Handle potential safety blocks and API errors safely
        try:
            reply_text = response.text
        except Exception as filter_err:
            if hasattr(response, 'prompt_feedback') and response.prompt_feedback:
                reply_text = f"Response blocked by safety filters. Feedback: {response.prompt_feedback}"
            else:
                reply_text = f"Could not retrieve response text. The content may have violated safety policies. Error: {str(filter_err)}"

        return jsonify({"reply": reply_text})

    except Exception as e:
        return jsonify({"reply": f"API Error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
