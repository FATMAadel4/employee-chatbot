# 🦁 ZooVerse Chatbot API

AI-powered training chatbot for the ZooVerse Employee App.  
Built with **FastAPI** + **OpenAI GPT-4o-mini**.

---

## ✨ Features

- 🤖 Role-based AI chatbot (Gate Staff / Animal Keeper)
- 🌐 Bilingual responses (Arabic & English) — auto-detected from message
- 💡 Suggested questions API for Flutter chips UI
- 🎬 Training videos API per role
- 📖 Auto-generated Swagger docs at `/docs`

---

## 📂 Project Structure

```
zooverse-chatbot/
├── main.py           # App entry point
├── prompts.py        # System prompts per role (gate / keeper)
├── suggestions.py    # Suggested questions per role & language
├── routers/
│   ├── chat.py       # POST /chat endpoint
│   └── videos.py     # GET /videos endpoints
├── requirements.txt
└── .env              # ← أنت بتعمله (مش موجود في الـ repo)
```

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/FATMAadel4/employee-chatbot.git
cd employee-chatbot
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the `.env` file 🔐

في الـ root folder (جنب `main.py`)، اعمل ملف اسمه `.env` وحط جوه:

```env
OPENAI_API_KEY=your_api_key_here
```

> **إزاي تجيب الـ API Key؟**
> 1. روح [platform.openai.com](https://platform.openai.com)
> 2. سجّل دخول → اضغط **API Keys** من القائمة الجانبية
> 3. اضغط **Create new secret key**
> 4. انسخ الـ key والصقه في الـ `.env`

> ⚠️ **مهم:** الـ `.env` موجود في `.gitignore` — ما بيترفعش على GitHub أبداً.

### 5. Run the server

```bash
uvicorn main:app --reload
```

### 6. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

### 🤖 Chat
```
POST /chat
```
**Body:**
```json
{
  "role": "keeper",
  "message": "إزاي أطعم حيوان؟"
}
```
**Response:**
```json
{
  "reply": "افتح 'My Animals' → اضغط 'Log Feeding' ..."
}
```
> اللغة بتتحدد أوتوماتيك من نص الـ message — عربي يرد عربي، إنجليزي يرد إنجليزي.

---

### 💡 Suggested Questions
```
GET /suggestions/{role}?lang=ar
```
**Example:** `GET /suggestions/keeper?lang=ar`

**Response:**
```json
[
  {"id": "keep_sel_1", "text": "إزاي أختار حيواناتي؟"},
  {"id": "keep_feed_1", "text": "إزاي أسجل إطعام؟"}
]
```

| Parameter | Values | Default |
|-----------|--------|---------|
| `role` | `gate` / `keeper` | — |
| `lang` | `ar` / `en` | `ar` |

---

### 🎬 Training Videos
```
GET /videos/{role}
GET /videos/{role}/required
```

---

## 🔐 Security Notes

```gitignore
# .gitignore
.env
.idea/
venv/
__pycache__/
```

- ❌ لا ترفع ملف `.env` على GitHub
- ❌ لا تشارك الـ API Key مع حد
- ✅ الـ `.gitignore` موجود في الـ repo بيحميك أوتوماتيك

---

## 🧠 Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | Your OpenAI API key 🔑 |

---

## 🛠️ Tech Stack

- **FastAPI** — Python web framework
- **OpenAI API** — GPT-4o-mini
- **Python 3.9+**
- **Uvicorn** — ASGI server
- **python-dotenv** — loads `.env` file

---

## 👩‍💻 Author

**Fatma Adel**  
GitHub: [github.com/FATMAadel4](https://github.com/FATMAadel4)

---

## 🚀 Future Improvements

- Firebase integration
- User authentication
- Video progress tracking
- Admin dashboard
- Multi-role support (Security, Vet, Show Staff)

---

> 💡 This project is part of the **ZooVerse Employee App** graduation system — designed for real-time training and operational support.
