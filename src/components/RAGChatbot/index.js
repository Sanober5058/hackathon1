import React, { useState, useEffect } from 'react';
import styles from './styles.module.css';

export default function RAGChatbot() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState([
    { role: 'bot', text: 'Hello! I am an AI assistant trained on this textbook. Ask me anything, or highlight text on the page to ask specific questions about it!' }
  ]);
  const [isLoading, setIsLoading] = useState(false);
  const [selectedText, setSelectedText] = useState('');

  // Listen for text selection
  useEffect(() => {
    const handleSelection = () => {
      const text = window.getSelection().toString().trim();
      if (text.length > 0) {
        setSelectedText(text);
      }
    };
    document.addEventListener('mouseup', handleSelection);
    return () => document.removeEventListener('mouseup', handleSelection);
  }, []);

  const handleSend = async () => {
    if (!query.trim()) return;

    const newMessages = [...messages, { role: 'user', text: query }];
    setMessages(newMessages);
    setQuery('');
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          query: query,
          user_id: 'dummy_user_123', // In a real app, get from Auth context
          selected_text: selectedText || null
        })
      });

      if (!response.ok) throw new Error('API Error');
      const data = await response.json();
      
      setMessages([...newMessages, { role: 'bot', text: data.answer }]);
    } catch (error) {
      setMessages([...newMessages, { role: 'bot', text: 'Error connecting to the RAG backend. Please ensure the FastAPI server is running.' }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={styles.chatbotWrapper}>
      {isOpen && (
        <div className={styles.chatbotWindow}>
          <div className={styles.chatbotHeader}>
            <h4>Physical AI Assistant</h4>
            <button onClick={() => setIsOpen(false)} className={styles.closeBtn}>×</button>
          </div>
          <div className={styles.chatbotBody}>
            {selectedText && (
              <div className={styles.selectedTextNotice}>
                <strong>Mode:</strong> Contextual Answering<br/>
                <small>Answering based on highlighted text.</small>
                <button className={styles.clearBtn} onClick={() => setSelectedText('')}>Clear</button>
              </div>
            )}
            <div className={styles.messageList}>
              {messages.map((msg, idx) => (
                <div key={idx} className={msg.role === 'bot' ? styles.botMessage : styles.userMessage}>
                  {msg.text}
                </div>
              ))}
              {isLoading && <div className={styles.botMessage}>Thinking...</div>}
            </div>
          </div>
          <div className={styles.chatbotFooter}>
            <input 
              type="text" 
              placeholder="Type your question..." 
              className={styles.inputField} 
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            />
            <button className={styles.sendBtn} onClick={handleSend} disabled={isLoading}>
              Send
            </button>
          </div>
        </div>
      )}
      {!isOpen && (
        <button 
          className={styles.chatbotToggle}
          onClick={() => setIsOpen(true)}
          title="Open AI Assistant"
        >
          🤖 Chat
        </button>
      )}
    </div>
  );
}
