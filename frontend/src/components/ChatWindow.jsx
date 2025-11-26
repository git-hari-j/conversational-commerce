import React, { useState } from 'react';
import useStore from '../store/useStore';
import MessageBubble from './MessageBubble';
import { chat } from '../services/api';

const ChatWindow = () => {
  const { chatHistory, addMessage, setSearchResults, setLoading } = useStore();
  const [input, setInput] = useState('');

  const handleSendMessage = async () => {
    if (input.trim() === '') return;

    const userMessage = { text: input, sender: 'user' };
    addMessage(userMessage);
    setInput('');
    setLoading(true);

    try {
      const response = await chat(input);
      addMessage({ text: "Here's what I found:", sender: 'bot' });
      setSearchResults(response.products);
    } catch (error) {
      addMessage({ text: 'Sorry, I encountered an error. Please try again.', sender: 'bot' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full bg-white rounded-lg shadow-md">
      <div className="flex-grow p-4 overflow-y-auto">
        {chatHistory.map((msg, index) => (
          <MessageBubble key={index} message={msg} />
        ))}
      </div>
      <div className="p-4 border-t border-gray-200">
        <div className="flex">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            className="w-full p-2 border border-gray-300 rounded-l-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Type your message..."
          />
          <button
            onClick={handleSendMessage}
            className="px-4 py-2 bg-blue-500 text-white rounded-r-md hover:bg-blue-600"
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatWindow;
