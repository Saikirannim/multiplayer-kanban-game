import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext';
import './DevConsole.css';

const DevConsole = () => {
  const [messageHistory, setMessageHistory] = useState([]); // History of all console messages
  const [currentCommand, setCurrentCommand] = useState(''); // Input command state
  const socket = useSocket(); // Access the WebSocket from context

  // Ref to keep track of the console history div
  const consoleEndRef = useRef(null);

  // Scroll the console to the bottom
  const scrollToBottom = () => {
    consoleEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  // Handle incoming messages from the server
  useEffect(() => {
    socket.on('terminal_server', (data) => {
      setMessageHistory((prevMessages) => [
        ...prevMessages,
        { sender: '', message: data.message }
      ]);
    });

    return () => {
      socket.off('terminal_server'); // Clean up the socket listener when the component unmounts
    };
  }, [socket]);

  // Handle sending the command to the server
  const sendCommand = () => {
    if (currentCommand.trim() === '') return; // Do nothing if the command is empty

    // Add the command to the local message history
    setMessageHistory((prevMessages) => [
      ...prevMessages,
      { sender: '>', message: currentCommand }
    ]);

    // Send the command to the server
    socket.emit('terminal_client', { command: currentCommand });

    // Clear the input field
    setCurrentCommand('');
  };

  // Listen for 'Enter' key to send command
  const handleKeyDown = (event) => {
    if (event.key === 'Enter') {
      sendCommand(); // Send the command when Enter is pressed
      event.preventDefault(); // Prevent any default behavior (like form submission)
    }
  };

  // Automatically scroll to the bottom when the message history changes
  useEffect(() => {
    scrollToBottom();
  }, [messageHistory]);

  return (
    <div className="console-container">
      <div className="console-history">
        {messageHistory.map((msg, index) => (
          <div key={index} className={`console-message ${msg.sender === 'Client' ? 'client-message' : 'server-message'}`}>
            <strong>{msg.sender} </strong>{msg.message}
          </div>
        ))}
        {/* This is a hidden div that the terminal will scroll into view to keep the console at the bottom */}
        <div ref={consoleEndRef}></div>
      </div>
      <div className="console-input-container">
        <input
          type="text"
          placeholder="Enter command..."
          value={currentCommand}
          onChange={(e) => setCurrentCommand(e.target.value)} // Update the command state
          onKeyDown={handleKeyDown} // Add listener for 'Enter' key
          className="console-input"
        />
        <button onClick={sendCommand} className="console-button">Send</button>
      </div>
    </div>
  );
};

export default DevConsole;
