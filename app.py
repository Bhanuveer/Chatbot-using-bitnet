from flask import Flask, jsonify, request
from main import tokenizer, model
import torch

app = Flask(__name__)

@app.route("/api/chat")
def chat():
    user_prompt = request.args.get('prompt', 'Hi')
    if not user_prompt:
        return jsonify({"error": "Missing prompt"}), 400

    messages = [
        {"role": "system", "content": "You are a helpful AI assistant."},
        {"role": "user", "content": user_prompt},
    ]

    prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    chat_input = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        chat_outputs = model.generate(**chat_input, max_new_tokens=200)
        response_text = tokenizer.decode(
            chat_outputs[0][chat_input['input_ids'].shape[-1]:],
            skip_special_tokens=True
        )

    return jsonify({"response": response_text})


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

