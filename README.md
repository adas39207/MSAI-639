# MSAI-631 AI Chatbot Project

A modern, interactive conversational agent built as a prototype for human-computer interaction research. This project replaces traditional legacy chatbot frameworks with a state-of-the-art machine learning stack, utilizing Hugging Face Transformers and a Gradio web interface.

## Features

* **Advanced Conversational AI:** Powered by Facebook's `blenderbot-400M-distill`, a robust sequence-to-sequence model designed specifically for natural, back-and-forth dialogue.
* **Interactive Web UI:** Hosted locally via Gradio, providing a clean, accessible chat interface with persistent conversation history.
* **Intelligent Error Handling:** Gracefully intercepts and responds to empty or malformed inputs to prevent application crashes.
* **Self-Aware Capabilities:** Recognizes specific trigger phrases (e.g., "help", "capabilities") to output a hardcoded list of its functional parameters.
* **Direct Model Inference:** Bypasses fragile pipeline abstractions by explicitly utilizing `AutoTokenizer` and `AutoModelForSeq2SeqLM` for stable, predictable tokenization and generation.

## Technology Stack

* **Python:** `v3.12`
* **Machine Learning:** `PyTorch` (`torch`)
* **NLP Library:** Hugging Face `transformers`
* **Interface:** `gradio`
* **Model:** `facebook/blenderbot-400M-distill`

## Prerequisites

To run this project locally, ensure you have the following installed:
* Python 3.12
* Anaconda (or Miniconda) for environment management
* Git

## Installation & Setup

**1. Clone the repository:**
```bash
git clone <your-github-repo-url>
cd MSAI631_Chatbot
```

**2. Create and activate a Conda environment:**
```bash
conda create --name MSAI631_HF_Gradio python=3.12
conda activate MSAI631_HF_Gradio
```
**3. Install dependencies:**
```bash
pip install transformers torch gradio
```

## Usage
To launch the chatbot, execute the main Python script from your terminal:
```bash
python app.py
```

Upon execution, the script will download the pre-trained Blenderbot weights (on the first run) and launch a local web server.

Open your web browser and navigate to the provided local URL (typically http://127.0.0.1:7860) to interact with the bot.


# Intelligent Recommendation Agent

A hybrid, deep-learning-powered recommendation system exposed through a conversational interface. This project demonstrates how to implement modern matrix factorization techniques while handling common Human-Computer Interaction (HCI) challenges like the "cold-start" problem.

## Features

*   **Deep Learning Collaborative Filtering:** Utilizes TensorFlow and neural embeddings to learn hidden features of users and items, providing personalized recommendations based on historical behavior.
*   **Cold-Start Mitigation:** Automatically detects new users who lack behavioral data and pivots to a Content-Based Filtering strategy (asking for preferred genres) to ensure immediate utility.
*   **Conversational UI:** Replaces traditional static data outputs with an interactive, stateful chat interface built with Gradio.
*   **In-Memory Mock Data:** Includes a lightweight, self-contained mock dataset (simulating a MovieLens-style database) so the app can be run immediately without external database connections.

## Prerequisites

To run this project, you will need Python 3.8+ and the following libraries installed:

```bash
pip install tensorflow pandas numpy gradio
```

## Project Structure
- **app.py:** The core application logic, including model initialization, tokenization, response generation, and Gradio UI configuration
- **app_with_ai.py:** The core AI logic, including model initialization, response generation, and Gradio UI configuration.
- **chatbot_recommender.py:** The core recommender logic, including model initialization, response generation, and Gradio UI configuration.

- **.gitignore:** Configured to exclude heavy environment files (venv/), Python cache (__pycache__/), and IDE configurations (.idea/).

## Author
- Ayan Das, University of the Cumberlands
- **MSAI 631:** Artificial Intelligence for Human-Computer Interaction
