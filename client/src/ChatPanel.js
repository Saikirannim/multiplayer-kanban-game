import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext';
import './ChatPanel.css';

const ChatPanel = ({ playerName }) => {
    const socket = useSocket();

    const [messageHistory, setMessageHistory] = useState([]); // History of all chat messages.
    const [currentMessage, setCurrentMessage] = useState(''); // The message currently being typed.

    const chatEndRef = useRef(null); // Reference to the end of the chat history. Used to scroll to the bottom.

    // Scroll the chat to the bottom. Used to keep the most current messages in view.
    const scrollToBottom = () => {
        chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    // Map the enter key to send chat messages.
    const handleKeyDown = (event) => {
        if (event.key === 'Enter') {
            handleOutgoingChat(); 
            event.preventDefault();
        }
    };

    const handleOutgoingChat = () => {
        if (currentMessage.trim() === '') return; // Do nothing if the current message field is empty.

        console.log("Sending message: ", currentMessage);

        socket.emit('chat_server', { message: currentMessage, senderName: playerName });

        setCurrentMessage(''); // Clear the current message field.
    };

    useEffect(() => {
        socket.on('chat_client', (data) => {
            console.log("chat from server", data);
            setMessageHistory((prevMessages) => [
                ...prevMessages,
                { sender: data.senderName, message: data.message }
            ]);
        });

        return () => {
            socket.off('chat_client');
        }
    }, [socket]);

    // Automatically scroll to the bottom when the message history changes.
    useEffect(() => {
        scrollToBottom();
    }, [messageHistory]);

    return (
        <div className="chat-container">
            <div className="chat-messages">
                {messageHistory.map((chat, index) => (
                    <div key={index} className="chat-message">
                        <strong>{chat.sender}: </strong> {chat.message}
                    </div>
                ))}
                <div ref={chatEndRef}></div>
            </div>

            <div className = "chat-input-container">
                <input
                    type="text"
                    placeholder="Type a message..."
                    value={currentMessage}
                    onChange={(e) => setCurrentMessage(e.target.value)}
                    className="chat-input"
                    onKeyDown={handleKeyDown}
                />
                <button onClick={handleOutgoingChat} className="chat-button">Send</button>
            </div>
        </div>
    );
    

};

export default ChatPanel;

