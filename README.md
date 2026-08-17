# 🧠 MeetingMind AI

**Turn meetings into actionable insights with AI.**

MeetingMind AI is an AI-powered meeting analysis application that can process meeting audio, transcribe conversations, generate summaries, extract action items and key decisions, identify unresolved questions, and let users **chat directly with the meeting transcript using Retrieval-Augmented Generation (RAG)**.

The project combines **Faster-Whisper**, **LangChain**, **Mistral AI**, **ChromaDB**, **Hugging Face embeddings**, and **Streamlit** to create an end-to-end meeting intelligence system.

---

## ✨ Features

* 🎙️ Automatic meeting transcription
* 📋 AI-generated meeting summaries
* ✅ Action item extraction
* ⚖️ Key decision extraction
* ❓ Open question detection
* 🏷️ Automatic meeting title generation
* 💬 Chat with your meeting using RAG
* 🔎 Semantic search over meeting transcripts
* 🌐 Streamlit-based dashboard

---

# 📸 Project Screenshots

## Home Page

<img width="2163" height="1206" alt="image" src="https://github.com/user-attachments/assets/94cf9cf3-fe83-4176-bab5-5f7a1cd59226" />


## Processing Screen

<img width="1860" height="1217" alt="image" src="https://github.com/user-attachments/assets/71021b30-742f-4021-b547-54dfc1837893" />


## RAG Chat Interface

<img width="2519" height="1264" alt="image" src="https://github.com/user-attachments/assets/fa77b2d0-6c0d-4944-a10f-482ae10758a8" />



# 🏗️ System Architecture

```text
Meeting URL / Audio File
          │
          ▼
    Audio Processing
          │
          ▼
   Audio Chunking
          │
          ▼
   Faster-Whisper
    Transcription
          │
          ▼
       Transcript
          │
          ├──────────────────────────────┐
          │                              │
          ▼                              ▼
   Mistral AI Analysis              RAG Pipeline
          │                              │
     ┌────┼─────┬─────┐                  ▼
     │    │     │     │          Text Chunking
     ▼    ▼     ▼     ▼                  │
 Summary Action Decisions Questions      ▼
 Items                           MiniLM Embeddings
                                         │
                                         ▼
                                     ChromaDB
                                         │
                                         ▼
                                      Retriever
                                         │
                                         ▼
                               Relevant Transcript
                                         │
                                         ▼
                                     Mistral AI
                                         │
                                         ▼
                                      Answer
```

---

# 🛠️ Tech Stack

| Technology                         | Purpose                                              |
| ---------------------------------- | ---------------------------------------------------- |
| **Python**                         | Main programming language                            |
| **Streamlit**                      | Web application interface                            |
| **LangChain**                      | LLM pipelines and RAG orchestration                  |
| **Mistral AI**                     | Summarization, extraction, title generation, and Q&A |
| **Faster-Whisper**                 | Speech-to-text transcription                         |
| **ChromaDB**                       | Persistent vector database                           |
| **Hugging Face**                   | Embedding model integration                          |
| **all-MiniLM-L6-v2**               | Transcript embeddings                                |
| **RecursiveCharacterTextSplitter** | Transcript chunking                                  |
| **Python Dotenv**                  | Environment-variable management                      |

---

# 📁 Project Structure

```text
MeetingMind-AI/
│
├── app.py
├── main.py
├── test.py
│
├── core/
│   ├── transcriber.py
│   ├── extractor.py
│   ├── summarize.py
│   ├── rag_engine.py
│   └── vectore_store.py
│
├── utils/
│   └── audio_processor.py
│
├── screenshots/
│   ├── home.png
│   ├── processing.png
│   ├── dashboard.png
│   └── chat.png
│
├── vector_db/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MeetingMind-AI.git
cd MeetingMind-AI
```

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Git Bash

```bash
source venv/Scripts/activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
WHISPER_MODEL=base
```

Never commit `.env` or API keys to GitHub.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

For the CLI version:

```bash
python main.py
```

---

# 🔮 Future Improvements

* Speaker diarization
* Timestamped transcripts
* Automatic deadline detection
* PDF meeting reports
* Meeting history
* Source citations in RAG answers
* Google Calendar integration
* Slack / Microsoft Teams integration
* PostgreSQL persistence
* User authentication
* Cloud deployment

---

# 📄 License

This project is intended for educational and research purposes.

You can add the **MIT License** if you want to make the project openly reusable.

---

# 👨‍💻 Author

**Your Name**

GitHub: `https://github.com/YOUR_USERNAME`

---

## ⭐ Support

If you find MeetingMind AI useful, consider giving the repository a ⭐.

**MeetingMind AI — Transform conversations into knowledge. 🧠**
