import { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import { Send, Bot, User, Loader, Trash2, Info } from 'lucide-react';
import './App.css';

const API_URL = 'http://localhost:8000';

function App() {
  const [messages, setMessages] = useState([
    {
      type: 'bot',
      content: '👋 Hi! I\'m SupportBot, your AI customer support assistant. I can help you with questions about our company, pricing, technical support, and more. How can I help you today?',
      sources: []
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [sessionId] = useState(`session_${Date.now()}`);
  const [stats, setStats] = useState(null);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom when new messages arrive
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Fetch stats on mount
  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/stats`);
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    const userMessage = input.trim();
    setInput('');

    // Add user message to chat
    setMessages(prev => [...prev, { type: 'user', content: userMessage }]);
    setLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, {
        message: userMessage,
        session_id: sessionId
      });

      // Add bot response to chat
      setMessages(prev => [...prev, {
        type: 'bot',
        content: response.data.response,
        sources: response.data.sources || []
      }]);

      // Refresh stats
      fetchStats();
    } catch (error) {
      console.error('Error sending message:', error);
      setMessages(prev => [...prev, {
        type: 'bot',
        content: '❌ Sorry, I encountered an error. Please try again or contact our support team.',
        sources: []
      }]);
    } finally {
      setLoading(false);
    }
  };

  const clearChat = async () => {
    try {
      await axios.delete(`${API_URL}/clear-session/${sessionId}`);
      setMessages([
        {
          type: 'bot',
          content: '🔄 Chat history cleared! How can I help you?',
          sources: []
        }
      ]);
      fetchStats();
    } catch (error) {
      console.error('Error clearing chat:', error);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const exampleQuestions = [
    "What are your pricing plans?",
    "How do I get started?",
    "What are your support hours?",
    "Tell me about your API",
    "How do I cancel my subscription?"
  ];

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="header-content">
          <div className="header-left">
            <Bot className="header-icon" size={32} />
            <div>
              <h1 className="header-title">SupportBot</h1>
              <p className="header-subtitle">AI Customer Support Assistant</p>
            </div>
          </div>
          <button onClick={clearChat} className="clear-button" title="Clear chat">
            <Trash2 size={20} />
          </button>
        </div>
      </header>

      {/* Main Chat Container */}
      <div className="chat-container">
        {/* Messages */}
        <div className="messages">
          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.type}`}>
              <div className="message-icon">
                {msg.type === 'bot' ? <Bot size={24} /> : <User size={24} />}
              </div>
              <div className="message-content">
                <div className="message-text">{msg.content}</div>
                {msg.sources && msg.sources.length > 0 && (
                  <div className="sources">
                    <Info size={14} />
                    <span>Sources: {msg.sources.join(', ')}</span>
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="message bot">
              <div className="message-icon">
                <Bot size={24} />
              </div>
              <div className="message-content">
                <div className="loading">
                  <Loader className="spinner" size={20} />
                  <span>Thinking...</span>
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Example Questions (show only at start) */}
        {messages.length === 1 && (
          <div className="examples">
            <p className="examples-title">Try asking:</p>
            <div className="examples-grid">
              {exampleQuestions.map((question, index) => (
                <button
                  key={index}
                  className="example-button"
                  onClick={() => {
                    setInput(question);
                  }}
                >
                  {question}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Input Area */}
        <div className="input-container">
          <div className="input-wrapper">
            <textarea
              className="input"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask me anything about TechCorp..."
              rows="1"
              disabled={loading}
            />
            <button
              className="send-button"
              onClick={sendMessage}
              disabled={!input.trim() || loading}
            >
              <Send size={20} />
            </button>
          </div>
          {stats && (
            <div className="stats">
              <span>Model: {stats.model}</span>
              <span>•</span>
              <span>Knowledge Base: {stats.knowledge_base_size} chunks</span>
              <span>•</span>
              <span>Active Sessions: {stats.active_sessions}</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;