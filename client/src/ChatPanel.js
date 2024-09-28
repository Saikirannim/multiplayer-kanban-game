import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext';
import './ChatPanel.css';

const ChatPanel = () => {
    // State to manage the chat messages and the current message being typed
    const [chatMessages, setChatMessages] = useState([]);
    const [currentMessage, setCurrentMessage] = useState('');

    const socket = useSocket(); // Access the WebSocket from context

    // Ref to keep track of the chat history div. Allows chat to scroll automatically.
    const chatEndRef = useRef(null); 

    // Scroll the chat to the bottom
    const scrollToBottom = () => {
        chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        // Update the chat message history when a new message is received.
        socket.on('chat_server', (data) => {
            console.log('Received chat_client event from server');

            setChatMessages((prevMessages) => [
                ...prevMessages,
                { sender: data.senderName, message: data.message }
            ]);
        });

        return () => {
            // Clean up the socket listener
            socket.off('chat_server');
        };

    }, [socket])

    const handleOutgoingChat = () => {
        if (currentMessage.trim() === '') return;

        console.log('Sending chat message:', currentMessage);

        // Emit the message to the server and clear the input field
        socket.emit('chat_client', { message: currentMessage });
        setCurrentMessage('');
    };

    // Listen for 'Enter' key to send chat message
    const handleKeyDown = (event) => {
        if (event.key === 'Enter') {
            handleOutgoingChat();
            event.preventDefault();
        }
    }

    useEffect(() => {
        scrollToBottom();
    }, [chatMessages]);

    return (
        <div className="chat-container">
            <div className="chat-messages">
                {chatMessages.map((chat, index) => (
                    <div key={index} className="chat-message">
                        <strong>{chat.sender}: </strong> {chat.message}
                    </div>
                ))}
                <div ref={chatEndRef}></div>
            </div>
        
            <div className="chat-input-container">
                <input
                    type="text"
                    placeholder="Type your message..."
                    value={currentMessage}
                    onChange={(e) => setCurrentMessage(e.target.value)} // Update the current message state
                    onKeyDown={handleKeyDown}
                    className="chat-input"
                />
                <button onClick={handleOutgoingChat} className="chat-button">Send</button>
            </div>
        </div>

    );


};
export default ChatPanel;