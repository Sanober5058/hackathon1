import React, { useState } from 'react';
import styles from './styles.module.css';

export default function ChatbotPlaceholder() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className={styles.chatbotWrapper}>
      {isOpen && (
        <div className={styles.chatbotWindow}>
          <div className={styles.chatbotHeader}>
            <h4>Physical AI Assistant (RAG)</h4>
            <button onClick={() => setIsOpen(false)} className={styles.closeBtn}>×</button>
          </div>
          <div className={styles.chatbotBody}>
            <div className={styles.messageList}>
              <div className={styles.botMessage}>
                Hello! I am an AI assistant trained on this textbook. Ask me anything about ROS 2, Gazebo, Isaac Sim, or VLA!
              </div>
            </div>
          </div>
          <div className={styles.chatbotFooter}>
            <input type="text" placeholder="Type your question..." className={styles.inputField} />
            <button className={styles.sendBtn}>Send</button>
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
