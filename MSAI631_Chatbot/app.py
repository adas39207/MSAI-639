import gradio as gr
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# 1. Bypass the 'pipeline' wrapper and load the model/tokenizer directly
model_name = "facebook/blenderbot-400M-distill"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def bot_response(message, history):
    # Assignment Requirement: Handle malformed input
    if not message or message.strip() == "":
        return "I didn't quite catch that. Please enter a valid question or prompt."

    # Assignment Requirement: List capabilities
    if message.lower() in ["help", "capabilities", "what can you do?"]:
        return ("Here is what I can do:\n"
                "1. Engage in casual conversation using direct model inference.\n"
                "2. Maintain chat history through a Gradio interface.\n"
                "3. Handle empty or malformed inputs gracefully.")

    # 2. Tokenize the user's input (convert text to tensor numbers)
    inputs = tokenizer(message, return_tensors="pt")

    # 3. Generate the AI response IDs
    reply_ids = model.generate(**inputs, max_new_tokens=100)

    # 4. Decode the tensor numbers back into human-readable text
    reply = tokenizer.decode(reply_ids[0], skip_special_tokens=True).strip()

    return reply if reply else "Hmm, I'm not sure what to say to that!"


# Create the web UI using Gradio's ChatInterface
ui = gr.ChatInterface(
    fn=bot_response,
    title="MSAI 631 AI Chatbot",
    description="A simple chatbot prototype utilizing Hugging Face Transformers and Gradio."
)

if __name__ == "__main__":
    ui.launch()