# BitNet AI Chatbot 🤖

A simple and friendly AI chatbot powered by Microsoft's BitNet model. You can chat with it through a nice web interface!

## What is this?

This project lets you run an AI chatbot on your computer. It uses Microsoft's BitNet-b1.58-2B model, which is a smart AI that can have conversations with you. Think of it like having a helpful assistant that can answer your questions and chat with you.

## What's inside?

- **main.py** - This loads the AI brain (the BitNet model) into memory
- **app.py** - A simple web service that lets other programs talk to the AI
- **gradio_app.py** - A beautiful chat interface where you can actually talk to the AI
- **client.py** - A simple way to test the chatbot from command line

## Before you start

You'll need:
- Python installed on your computer
- A virtual environment (already set up in this project!)
- The gradio library to create the chat interface

## How to use it

### Step 1: Start the AI service

Open a terminal and run:
```bash
source venv/bin/activate
python app.py
```

This starts the AI brain. Keep this terminal window open!

### Step 2: Open the chat interface

Open another terminal and run:
```bash
source venv/bin/activate
python gradio_app.py
```

This will open a chat window in your browser. You'll also get a special link that you can share with others to let them chat with your AI too!

### Step 3: Start chatting!

Just type your message in the chat box and hit "Send". The AI will respond to you. It's that simple!

## Tips

- The first time you run it, the AI might take a moment to "wake up" - that's normal!
- You can clear the chat history by clicking the "Clear Chat" button
- If you want others to use your chatbot over the internet, Gradio will give you a shareable link
- To stop the chatbot, just press `Ctrl+C` in the terminal windows

## Troubleshooting

**Problem:** Can't connect to the AI
- **Solution:** Make sure `app.py` is running first before you start `gradio_app.py`

**Problem:** Import error with gradio
- **Solution:** Make sure you don't have any files named `gradio.py` in your folder - it confuses Python!

**Problem:** AI responses are slow
- **Solution:** That's normal! AI needs time to think. Grab a coffee ☕

## What makes this cool?

- Uses the efficient BitNet model (less power hungry than big AI models)
- Easy to share with friends through the Gradio link
- Remembers your conversation while you chat
- Clean and simple interface - no complicated setup needed!

## Made with ❤️

Built using:
- Microsoft BitNet model
- Flask for the API
- Gradio for the chat interface
- PyTorch for running the AI

---

Enjoy chatting with your AI! 🎉
