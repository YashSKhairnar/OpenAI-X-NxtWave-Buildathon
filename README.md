# Legal Assistant Prototype

## Overview
**Legal Assistant Prototype** is an interactive web application designed to help users understand Indian laws in simple terms. It provides guidance for everyday legal scenarios such as traffic rules, consumer rights, cybercrime, and women's safety.

Users can type legal questions, describe scenarios, or upload images to receive step-by-step advice. The prototype works **offline using preloaded verified legal data**, making it fully functional without AI APIs.

---

## Features
- Select legal category: Traffic Laws, Consumer Rights, Cybercrime & IT Laws, Women Safety & Rights.
- Ask preloaded or custom questions.
- Describe scenarios or upload images for guidance.
- Chat-style interface for a conversational experience.
- Download chat history for future reference.
- Fully functional offline.

---

## How to Run Locally
1. **Clone the repository**
```bash
git clone https://github.com/yourusername/LegalAssistantPrototype.git
cd LegalAssistantPrototype

2. Install dependencies
pip install -r requirements.txt

3.Run the app
streamlit run app.py

4.AI Integration / Future Enhancement
## AI Integration / Future Enhancement
Currently, the app works offline with preloaded legal data.
With AI integration, this app could become a fully AI-powered Legal Assistant, providing live, context-aware guidance for any legal question or scenario.
With AI integration (OpenAI GPT API or other models), it could:
- Answer any legal question dynamically, beyond the preloaded dataset.
- Analyze scenario descriptions and images to provide actionable guidance.
- Support multiple languages (English, Hindi, Marathi).
- Summarize legal documents and provide step-by-step instructions.
- Offer a fully interactive, AI-powered legal assistant experience.

5.Project Structure
## Project Structure
LegalAssistantPrototype/
├── app.py               # Streamlit web app
├── legal_content.py     # Preloaded legal data and suggested questions
├── requirements.txt     # Python dependencies
└── README.md            # This file

6.Hackathon Note
## Hackathon Note
This is a fully functional prototype demonstrating the concept and user interface. 
AI integration is optional but would significantly enhance functionality.

  ## License
This project is for hackathon purposes and can be freely used for educational or demonstration purposes.


