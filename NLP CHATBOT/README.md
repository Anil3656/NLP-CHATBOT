# 🤖 NLP Chatbot — BlenderBot + Streamlit

A General Q&A Chatbot powered by HuggingFace's BlenderBot-400M running fully locally, with a clean Streamlit UI.

---

## 📁 Project Structure

```
nlp-chatbot/
├── app.py              # Streamlit UI
├── chatbot.py          # HuggingFace model logic
├── requirements.txt    # Python dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone / navigate to project folder
```bash
cd nlp-chatbot
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ First install downloads PyTorch + Transformers — may take a few minutes.

---

## 🚀 Run the App

```bash
streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

---

## 💬 How to Use

1. Click **"🚀 Load Model"** in the sidebar (downloads ~800MB on first run, cached after)
2. Type your message in the input box
3. Click **Send ➤** or press Enter
4. Use **🗑️ Clear Chat** to reset the conversation

---

## 🧠 Model Info

| Property | Value |
|---|---|
| Model | `facebook/blenderbot-400M-distill` |
| Parameters | ~400 Million |
| Task | Open-domain conversation |
| Runs | Fully local (no API key needed) |

---

## 🔧 Customization Tips

- **Swap model**: Change `MODEL_NAME` in `chatbot.py` to any HuggingFace conversational model
- **History length**: Adjust the `6` in `chatbot.py` to keep more/less context
- **UI theme**: Edit the CSS in `app.py` under the `Custom CSS` section