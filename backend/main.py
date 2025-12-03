"""
SupportBot Backend - AI Customer Support Agent with RAG
Built with FastAPI, LangChain, and OpenAI GPT-4o-mini
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

# LangChain imports
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.documents import Document

# Load environment variables
load_dotenv()

app = FastAPI(title="SupportBot API", version="1.0.0")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# DATA MODELS
# ============================================================================

class ChatMessage(BaseModel):
    """Request model for chat messages"""
    message: str
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    """Response model for chat messages"""
    response: str
    sources: List[str] = []
    session_id: str

class KnowledgeBase(BaseModel):
    """Model for adding knowledge to the vector store"""
    content: str
    metadata: Optional[dict] = {}

# ============================================================================
# KNOWLEDGE BASE - Sample Company FAQs
# ============================================================================

SAMPLE_KNOWLEDGE = [
    {
        "content": """
        Company Overview:
        TechCorp is a leading software development company specializing in web and mobile applications.
        We were founded in 2020 and have served over 500 clients worldwide.
        Our mission is to build innovative solutions that help businesses grow.
        """,
        "metadata": {"category": "company_info", "topic": "overview"}
    },
    {
        "content": """
        Pricing and Plans:
        We offer three pricing tiers:
        - Starter Plan: $99/month - Includes basic features and email support
        - Professional Plan: $299/month - Includes advanced features, priority support, and API access
        - Enterprise Plan: Custom pricing - Includes all features, dedicated account manager, and SLA
        All plans come with a 14-day free trial. No credit card required.
        """,
        "metadata": {"category": "pricing", "topic": "plans"}
    },
    {
        "content": """
        Support Hours and Contact:
        Our support team is available Monday-Friday, 9 AM - 6 PM EST.
        You can reach us via:
        - Email: support@techcorp.com (Response within 24 hours)
        - Live Chat: Available on our website during business hours
        - Phone: 1-800-TECHCORP (Priority support customers only)
        For urgent issues outside business hours, email emergency@techcorp.com
        """,
        "metadata": {"category": "support", "topic": "contact"}
    },
    {
        "content": """
        Getting Started Guide:
        1. Sign up for a free trial at techcorp.com/signup
        2. Verify your email address
        3. Complete the onboarding wizard (takes about 5 minutes)
        4. Connect your first project
        5. Invite team members (optional)
        6. Start building!
        
        We recommend watching our 10-minute quickstart video for new users.
        """,
        "metadata": {"category": "onboarding", "topic": "getting_started"}
    },
    {
        "content": """
        API Documentation:
        Our RESTful API is available to Professional and Enterprise customers.
        Base URL: https://api.techcorp.com/v1
        Authentication: Bearer token (available in your dashboard)
        Rate Limits: 1000 requests/hour for Professional, unlimited for Enterprise
        Documentation: https://docs.techcorp.com/api
        SDKs available for: Python, JavaScript, Ruby, and PHP
        """,
        "metadata": {"category": "technical", "topic": "api"}
    },
    {
        "content": """
        Billing and Cancellation:
        - Billing is processed on the first day of each month
        - We accept credit cards, PayPal, and wire transfer (Enterprise only)
        - You can cancel anytime from your account settings
        - No cancellation fees
        - Refunds are available within 30 days of purchase if you're not satisfied
        - Downgrades take effect at the next billing cycle
        """,
        "metadata": {"category": "billing", "topic": "payments"}
    },
    {
        "content": """
        Security and Compliance:
        - We are SOC 2 Type II certified
        - GDPR and CCPA compliant
        - All data is encrypted at rest and in transit (AES-256)
        - Regular security audits by third-party firms
        - 99.9% uptime SLA for Enterprise customers
        - Data backups every 6 hours
        - Optional on-premise deployment available
        """,
        "metadata": {"category": "security", "topic": "compliance"}
    },
    {
        "content": """
        Common Issues and Solutions:
        
        Issue: Can't log in
        Solution: Try resetting your password. If that doesn't work, clear your browser cache or try incognito mode.
        
        Issue: API requests failing
        Solution: Check that your API key is valid and you haven't exceeded rate limits. View your usage in the dashboard.
        
        Issue: Slow performance
        Solution: Check our status page at status.techcorp.com. If all systems are operational, try clearing your cache.
        
        Issue: Missing features
        Solution: Some features are tier-specific. Check your current plan in account settings.
        """,
        "metadata": {"category": "troubleshooting", "topic": "common_issues"}
    }
]

# ============================================================================
# GLOBAL VARIABLES
# ============================================================================

# Store vector database and conversation chains per session
vector_store = None
conversation_chains = {}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def initialize_vector_store():
    """Initialize the vector store with sample knowledge base"""
    global vector_store
    
    # Create embeddings
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Convert sample knowledge to Document objects
    documents = [
        Document(page_content=item["content"], metadata=item["metadata"])
        for item in SAMPLE_KNOWLEDGE
    ]
    
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    split_docs = text_splitter.split_documents(documents)
    
    # Create vector store
    vector_store = Chroma.from_documents(
        documents=split_docs,
        embedding=embeddings,
        collection_name="supportbot_kb"
    )
    
    print(f"✅ Vector store initialized with {len(split_docs)} document chunks")
    return vector_store


def get_conversation_chain(session_id: str):
    """Get or create a conversation chain for a session"""
    if session_id not in conversation_chains:
        # Create LLM
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Create memory
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        # Create conversational chain with RAG
        conversation_chains[session_id] = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=vector_store.as_retriever(search_kwargs={"k": 3}),
            memory=memory,
            return_source_documents=True,
            verbose=True
        )
    
    return conversation_chains[session_id]


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Initialize vector store on startup"""
    initialize_vector_store()


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "SupportBot API is running!",
        "status": "healthy",
        "version": "1.0.0"
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """
    Chat endpoint - sends message to AI agent and returns response
    Uses RAG to answer questions from the knowledge base
    """
    try:
        # Get or create conversation chain for this session
        chain = get_conversation_chain(message.session_id)
        
        # Get response from the chain
        result = chain({"question": message.message})
        
        # Extract source documents
        sources = []
        if "source_documents" in result:
            sources = [
                doc.metadata.get("topic", "unknown") 
                for doc in result["source_documents"]
            ]
        
        return ChatResponse(
            response=result["answer"],
            sources=list(set(sources)),  # Remove duplicates
            session_id=message.session_id
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@app.post("/add-knowledge")
async def add_knowledge(knowledge: KnowledgeBase):
    """
    Add new knowledge to the vector store
    Useful for dynamically updating the knowledge base
    """
    try:
        # Create document
        doc = Document(
            page_content=knowledge.content,
            metadata=knowledge.metadata
        )
        
        # Split if needed
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        split_docs = text_splitter.split_documents([doc])
        
        # Add to vector store
        vector_store.add_documents(split_docs)
        
        return {
            "message": "Knowledge added successfully",
            "chunks_added": len(split_docs)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding knowledge: {str(e)}")


@app.delete("/clear-session/{session_id}")
async def clear_session(session_id: str):
    """Clear conversation history for a session"""
    if session_id in conversation_chains:
        del conversation_chains[session_id]
        return {"message": f"Session {session_id} cleared"}
    return {"message": f"Session {session_id} not found"}


@app.get("/stats")
async def get_stats():
    """Get statistics about the chatbot"""
    return {
        "active_sessions": len(conversation_chains),
        "knowledge_base_size": vector_store._collection.count() if vector_store else 0,
        "model": "gpt-4o-mini",
        "embedding_model": "text-embedding-3-small"
    }


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)