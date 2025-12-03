# 🤖 SupportBot - AI Customer Support Agent

A production-ready AI chatbot built with React, FastAPI, LangChain, and OpenAI GPT-4o-mini. Features intelligent RAG (Retrieval-Augmented Generation) for answering customer questions from a knowledge base with source citations.

## 📸 Screenshots

![SupportBot Main Interface](./screenshots/supportbot-main.png)
*Clean welcome screen with example question prompts*

![Pricing Query](./screenshots/supportbot-pricing.png)
*RAG-powered response with source citations*

![API Information](./screenshots/supportbot-api.png)
*Detailed API documentation from knowledge base*

![Multi-turn Conversation](./screenshots/supportbot-conversation.png)
*Conversational memory maintaining context across messages*

---

## ✨ Features

### Core Functionality
- 🤖 **AI-Powered Responses** - Uses OpenAI GPT-4o-mini for intelligent answers
- 📚 **RAG System** - Retrieves relevant information from vector database
- 💬 **Conversational Memory** - Maintains context throughout conversation
- 🔍 **Source Citations** - Shows which knowledge base topics were used
- 🎯 **Smart Routing** - Automatically finds relevant information
- 🧠 **Session Management** - Separate conversation threads per user
- ⚡ **Real-time Chat** - Instant responses with loading indicators

### UI/UX Highlights
- 🌙 **Dark Mode** - Beautiful midnight blue theme
- 💫 **Smooth Animations** - Slide-in messages and transitions
- 📱 **Fully Responsive** - Works on mobile, tablet, and desktop
- 🎨 **Modern Design** - Clean, professional interface
- 💡 **Example Questions** - Quick-start prompts for users
- 🔄 **Clear Chat** - Reset conversation history
- 📊 **Stats Display** - Shows model info, knowledge base size, sessions

---

## 🛠️ Tech Stack

### Backend
- **FastAPI 0.115+** - Modern async Python web framework
- **LangChain Classic** - LLM orchestration and chains
- **OpenAI GPT-4o-mini** - Cost-effective language model
- **ChromaDB** - Vector database for embeddings
- **OpenAI Embeddings** - text-embedding-3-small model
- **Python 3.11+** - Latest Python features

### Frontend
- **React 19** - Latest React with Vite
- **Axios** - HTTP client for API calls
- **Lucide React** - Beautiful icon library
- **CSS3** - Custom dark mode styling

### AI/ML Components
- **RAG (Retrieval-Augmented Generation)** - Knowledge base integration
- **Vector Embeddings** - Semantic search capability
- **Conversational Memory** - Context retention
- **LangChain ConversationalRetrievalChain** - Agent framework

---

## 🚀 Getting Started

### Prerequisites
- Node.js 16+ and npm
- Python 3.11+
- OpenAI API key

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install fastapi uvicorn openai python-dotenv langchain langchain-openai langchain-community langchain-text-splitters langchain-core chromadb pydantic langchain-classic
```

4. **Create `.env` file:**
```env
OPENAI_API_KEY=your_openai_api_key_here
```

5. **Run the backend:**
```bash
python3 main.py
```

Backend will start on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Run the development server:**
```bash
npm run dev
```

Frontend will start on `http://localhost:5173`

---

## 📂 Project Structure

```
SupportBot/
├── backend/
│   ├── main.py                 # FastAPI app with RAG implementation
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Environment variables (not in git)
│   ├── .env.example           # Environment template
│   ├── .gitignore             # Git ignore rules
│   └── venv/                  # Virtual environment
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main chat interface
│   │   ├── App.css            # Dark mode styling
│   │   ├── index.css          # Base styles
│   │   └── main.jsx           # React entry point
│   ├── package.json           # Node dependencies
│   └── node_modules/          # Node packages
│
├── screenshots/               # Portfolio screenshots
└── README.md                  # This file
```

---

## 🎯 How It Works

### RAG Architecture

1. **Knowledge Base** - Pre-loaded with company FAQs (pricing, support, API, etc.)
2. **Vector Embeddings** - Text chunks are embedded using OpenAI's embedding model
3. **Semantic Search** - User questions are matched against knowledge base
4. **Context Retrieval** - Top 3 most relevant chunks are retrieved
5. **LLM Generation** - GPT-4o-mini generates answer using retrieved context
6. **Source Attribution** - Returns which topics were used to answer

### Conversation Flow

```
User Question
     ↓
Convert to Embedding
     ↓
Search Vector DB (ChromaDB)
     ↓
Retrieve Top 3 Matches
     ↓
Combine with Chat History
     ↓
Send to GPT-4o-mini
     ↓
Generate Response
     ↓
Return Answer + Sources
```

---

## 📋 API Endpoints

### `POST /chat`
Send a message to the chatbot.

**Request:**
```json
{
  "message": "What are your pricing plans?",
  "session_id": "session_12345"
}
```

**Response:**
```json
{
  "response": "We offer three pricing tiers: Starter ($99/month), Professional ($299/month), and Enterprise (custom pricing)...",
  "sources": ["pricing", "plans"],
  "session_id": "session_12345"
}
```

### `POST /add-knowledge`
Add new content to the knowledge base.

**Request:**
```json
{
  "content": "Our new feature allows...",
  "metadata": {
    "category": "features",
    "topic": "new_feature"
  }
}
```

### `DELETE /clear-session/{session_id}`
Clear conversation history for a session.

### `GET /stats`
Get chatbot statistics.

**Response:**
```json
{
  "active_sessions": 3,
  "knowledge_base_size": 24,
  "model": "gpt-4o-mini",
  "embedding_model": "text-embedding-3-small"
}
```

### `GET /`
Health check endpoint.

---

## 🧠 Knowledge Base

The chatbot comes pre-loaded with knowledge about:

- **Company Overview** - Mission, history, client info
- **Pricing & Plans** - Starter, Professional, Enterprise tiers
- **Support Hours** - Contact methods and availability
- **Getting Started** - Onboarding guide
- **API Documentation** - Endpoints, authentication, SDKs
- **Billing & Cancellation** - Payment methods, refund policy
- **Security & Compliance** - SOC 2, GDPR, encryption
- **Troubleshooting** - Common issues and solutions

You can easily add more knowledge via the `/add-knowledge` endpoint!

---

## 🎓 Skills Demonstrated

### AI/ML Integration
- ✅ RAG (Retrieval-Augmented Generation) implementation
- ✅ Vector embeddings and semantic search
- ✅ LangChain agent framework
- ✅ Conversational AI with memory
- ✅ Prompt engineering for consistent responses

### Backend Development
- ✅ FastAPI REST API architecture
- ✅ Async Python programming
- ✅ Vector database integration (ChromaDB)
- ✅ Session management
- ✅ Error handling and validation

### Frontend Development
- ✅ React component architecture
- ✅ Real-time chat interface
- ✅ Responsive design (mobile-first)
- ✅ Dark mode implementation
- ✅ Smooth animations and UX

### Professional Practices
- ✅ Clean, modular code organization
- ✅ Environment variable management
- ✅ API documentation
- ✅ Production-ready error handling
- ✅ Comprehensive README

---

## 💡 Customization Guide

### Adding Your Own Knowledge Base

Edit the `SAMPLE_KNOWLEDGE` array in `backend/main.py`:

```python
SAMPLE_KNOWLEDGE = [
    {
        "content": """
        Your custom content here...
        """,
        "metadata": {"category": "your_category", "topic": "your_topic"}
    },
    # Add more...
]
```

### Changing the AI Model

In `backend/main.py`, update the model name:

```python
llm = ChatOpenAI(
    model="gpt-4o",  # or "gpt-4", "gpt-3.5-turbo"
    temperature=0.7,
)
```

### Adjusting RAG Parameters

Modify retrieval settings in `get_conversation_chain()`:

```python
retriever=vector_store.as_retriever(
    search_kwargs={"k": 3}  # Number of chunks to retrieve
)
```

### Customizing the UI Theme

Edit colors in `frontend/src/App.css`:

```css
.app {
  background: linear-gradient(135deg, #your-color-1 0%, #your-color-2 100%);
}
```

---

## 📊 Performance & Cost

### OpenAI API Costs (Approximate)
- **GPT-4o-mini**: ~$0.00015 per message (input + output)
- **Embeddings**: ~$0.000001 per document chunk
- **Typical conversation (10 messages)**: ~$0.0015

### Performance Metrics
- **Average Response Time**: 1-2 seconds
- **Vector Search Latency**: <100ms
- **Memory per Session**: ~50KB
- **Concurrent Sessions**: 100+ (depending on server)

---

## 🚀 Deployment

### Backend (Render, Railway, or AWS)

1. Install dependencies from `requirements.txt`
2. Set `OPENAI_API_KEY` environment variable
3. Run: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Frontend (Vercel, Netlify, or AWS)

1. Update API URL in `App.jsx`:
```javascript
const API_URL = 'https://your-backend-url.com';
```

2. Build: `npm run build`
3. Deploy the `dist/` folder

---

## 🔒 Security Notes

- ✅ Never commit `.env` file to Git
- ✅ Use environment variables for API keys
- ✅ Enable CORS only for trusted domains in production
- ✅ Implement rate limiting for production use
- ✅ Add authentication for sensitive knowledge bases
- ✅ Monitor API usage to prevent abuse

---

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python3 --version` (need 3.11+)
- Verify all packages installed: `pip list`
- Check `.env` file exists with valid OpenAI API key

### Frontend can't connect to backend
- Ensure backend is running on port 8000
- Check CORS settings in `main.py`
- Verify API_URL in `App.jsx` is correct

### "No module named 'langchain.chains'" error
- Install langchain-classic: `pip install langchain-classic`
- Update imports to use `langchain_classic`

### ChromaDB errors
- Delete `chroma_db/` folder and restart
- Ensure OpenAI API key is valid for embeddings

---

## 🎯 Real-World Use Cases

This chatbot can be adapted for:

- **Customer Support** - Answer FAQs, troubleshooting
- **Internal Help Desk** - Employee onboarding, IT support
- **Product Documentation** - Interactive docs explorer
- **Sales Assistant** - Product info, pricing questions
- **Educational Tutor** - Course material Q&A
- **HR Assistant** - Policy questions, benefits info

---

## 🔮 Future Enhancements

Potential improvements:

- [ ] Multi-language support
- [ ] Voice input/output
- [ ] File upload for dynamic knowledge base
- [ ] Admin panel for knowledge management
- [ ] Analytics dashboard (user questions, response quality)
- [ ] Integration with Slack/Discord/WhatsApp
- [ ] Sentiment analysis
- [ ] Automated escalation to human agents
- [ ] Custom branding per tenant
- [ ] A/B testing for response quality

---

## 📚 Learning Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [ChromaDB Guide](https://docs.trychroma.com/)
- [RAG Tutorial](https://www.pinecone.io/learn/retrieval-augmented-generation/)

---

## 📄 License

This is a portfolio demonstration project. Feel free to use and modify!

---

## 👨‍💻 About

Built by **Raymond** as part of a comprehensive freelance developer portfolio.

**Technologies:** React, FastAPI, LangChain, OpenAI, ChromaDB, Python, JavaScript

**Skills Showcased:** AI/ML Integration, RAG Systems, Full-Stack Development, Modern Web Development

---

## 🎉 Acknowledgments

- OpenAI for GPT-4o-mini and embeddings
- LangChain for excellent LLM orchestration
- ChromaDB for vector storage
- FastAPI for the amazing web framework
- React team for the frontend library

---

**⭐ If you found this project helpful, please star it on GitHub!**

---

*Last Updated: December 2025*