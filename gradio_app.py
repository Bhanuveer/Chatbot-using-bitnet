import gradio as gr
import requests

# Store chat history in Gradio
chat_history = []

# Define the function that calls your Flask API
def get_response(messages):
    """
    messages: list of dicts [{"role": "user", "content": "..."},
                              {"role": "assistant", "content": "..."}]
    """
    # Convert messages to a single string for the API
    prompt_text = ""
    for msg in messages:
        if msg["role"] == "user":
            prompt_text += f"User: {msg['content']}\n"
        else:
            prompt_text += f"Assistant: {msg['content']}\n"

    url = "http://127.0.0.1:5000/api/chat"
    params = {"prompt": prompt_text}
    try:
        resp = requests.get(url, params=params, timeout=60)
        if resp.status_code == 200:
            return resp.json().get("response", "No response from model.")
        else:
            return f"Error: {resp.status_code}"
    except Exception as e:
        return f"❌ Connection error: {e}"

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## 🤖 TeamBhanu Context-Aware Chatbot")
    chat_box = gr.Chatbot()
    user_input = gr.Textbox(label="Type your message here...")
    send_btn = gr.Button("Send")
    clear_btn = gr.Button("Clear Chat")

    def chat_fn(history, message):
        # Add user message to chat history
        chat_history.append({"role": "user", "content": message})

        # Get assistant reply using full history
        response = get_response(chat_history)

        # Add assistant reply to chat history
        chat_history.append({"role": "assistant", "content": response})

        # Update Gradio chatbox
        display_history = [(msg["content"], "") if msg["role"]=="user" else ("", msg["content"]) for msg in chat_history]
        return display_history, ""

    def clear_fn():
        chat_history.clear()
        return [], ""

    send_btn.click(chat_fn, inputs=[chat_box, user_input], outputs=[chat_box, user_input])
    clear_btn.click(clear_fn, inputs=[], outputs=[chat_box, user_input])

demo.launch()
