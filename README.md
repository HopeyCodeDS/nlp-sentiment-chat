# nlp-sentiment-chat

This project explores **Natural Language Processing (NLP)** techniques for **sentiment and aspect-based analysis**, combined with a chatbot interface built using **Ollama**.  
It demonstrates three different approaches to **Aspect-Based Sentiment Analysis (ABSA)**:

## 🚀 Features
- **Ollama Chatbot** – interactive chatbot interface.
- **Aspect-Based Sentiment Analysis (ABSA)**  
  - *Spacy*: identifies sentiments within text.  
  - *Machine Learning*: extracts aspects for analysis.  
  - *Local LLM*: leverages prompt engineering for aspect + sentiment detection.  

## 🧩 Problem Breakdown
- **With Spacy** → How do you identify the *sentiments*?  
- **With Machine Learning** → How do you identify the *aspects*?  
- **With Local LLM** → How do you develop the *appropriate prompts*?  

---

## ⚡ Setup & Installation
1. Clone the repo:
   ```bash
   git clone https://github.com/HopeyCodeDS/nlp-sentiment-chat.git
   cd nlp-sentiment-chat
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate          # macOS/Linux
   venv/Scripts/activate             # Windows
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
   
---

## 📊 Usage

Run the chatbot:
   ```bash
   python chatbot/streamlit_app.py
   ```
---

📜 License

This project is licensed under the MIT License.
