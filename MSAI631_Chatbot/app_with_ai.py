import os
import gradio as gr
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient
from dotenv import load_dotenv

# Load environment variables securely
load_dotenv()

# 1. Initialize Azure AI Language Service (Sentiment Analysis)
endpoint = os.environ.get("MicrosoftAIServiceEndpoint")
key = os.environ.get("MicrosoftAPIKey")

# Temporary debugging lines
print(f"DEBUG - Endpoint loaded: {endpoint}")
print(f"DEBUG - Key loaded: {key}")

credential = AzureKeyCredential(key)

text_analytics_client = TextAnalyticsClient(endpoint=endpoint, credential=credential)

# 2. Initialize Hugging Face Chat Model
model_name = "facebook/blenderbot-400M-distill"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def bot_response(message, history):
    # Handle malformed input
    if not message or message.strip() == "":
        return "I didn't quite catch that. Please enter a valid question or prompt."

    if message.lower() in ["help", "capabilities", "what can you do?"]:
        return "I can chat with you and analyze the sentiment of your messages using Azure AI!"

    # --- AI Integration Part 1: Azure Sentiment Analysis ---
    try:
        documents = [{"id": "1", "language": "en", "text": message}]
        sentiment_response = text_analytics_client.analyze_sentiment(documents)
        detected_sentiment = sentiment_response[0].sentiment
    except Exception as e:
        detected_sentiment = "unknown"

    # Define color logic for the UI tag
    color_map = {
        "positive": "#10b981",  # Emerald green
        "negative": "#ef4444",  # Red
        "neutral": "#6b7280",  # Gray
        "mixed": "#8b5cf6",  # Purple
        "unknown": "#f59e0b"  # Amber
    }
    tag_color = color_map.get(detected_sentiment, color_map["unknown"])

    # Create the HTML badge
    sentiment_badge = f"<span style='background-color: {tag_color}; color: white; padding: 4px 8px; border-radius: 6px; font-size: 0.85em; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;'>{detected_sentiment}</span>"

    # --- AI Integration Part 2: Hugging Face Chat Generation ---
    inputs = tokenizer(message, return_tensors="pt")
    reply_ids = model.generate(**inputs, max_new_tokens=100)
    chat_reply = tokenizer.decode(reply_ids[0], skip_special_tokens=True).strip()

    # Combine the HTML tag and the AI response with a line break
    final_output = f"{sentiment_badge}<br><br>{chat_reply}"

    return final_output if chat_reply else "Hmm, I'm not sure what to say to that!"


# Create the interactive web UI
ui = gr.ChatInterface(
    fn=bot_response,
    title="Integrated AI Chatbot",
    description="A hybrid bot utilizing Hugging Face for conversation and Azure AI for sentiment analysis."
)

if __name__ == "__main__":
    ui.launch()