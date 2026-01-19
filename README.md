# 📺 YouTube AI Chat Assistant
### Chat with any YouTube Video using RAG (Retrieval-Augmented Generation)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)]([YOUR_DEPLOYED_APP_LINK])
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

## 🚀 Overview
This project is an AI-powered web application that allows users to "talk" to a YouTube video. It uses **LangChain** and **OpenAI** to extract transcripts, process them into searchable segments, and provide instant, accurate answers based only on the video content.

### 💡 Why this is useful:
- **Save Time**: Get summaries and specific answers without watching long videos.
- **Educational Aid**: Quickly find explanations for complex topics in tutorials.
- **Accuracy**: Uses RAG to ensure the AI only answers based on the video context, reducing "hallucinations."

---

## 🛠️ The Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/) (Web Interface)
- **AI Framework**: [LangChain](https://www.langchain.com/) (RAG Pipeline)
- **LLM**: OpenAI GPT-4o-mini
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Embeddings**: OpenAI `text-embedding-3-small`



---

## 🏗️ How It Works
1. **Extraction**: The app fetches the transcript using `youtube-transcript-api`.
2. **Chunking**: Large transcripts are broken into smaller, meaningful 1000-character pieces.
3. **Vectorization**: These pieces are converted into mathematical "embeddings."
4. **Retrieval**: When you ask a question, the app finds the most relevant chunks in the video.
5. **Generation**: The LLM synthesizes the final answer using those specific chunks as context.

---

## ⚙️ Local Setup
If you want to run this project on your own machine:

1. **Clone the repo**:
   ```bash
   git clone [https://github.com/](https://github.com/)[YOUR_USERNAME]/[YOUR_REPO_NAME].git
   cd [YOUR_REPO_NAME]
