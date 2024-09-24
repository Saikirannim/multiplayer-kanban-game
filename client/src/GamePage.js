import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
import PlayerList from './PlayerList';
import DevConsole from './DevConsole'; // Import the Console component
import './GamePage.css'; // Import the CSS file

const GamePage = () => {
  const { playerName, gameCode } = useParams(); // Access the route parameters
  const socket = useSocket();

  // State to manage the chat messages and the current message being typed
  const [chatMessages, setChatMessages] = useState([]);
  const [currentMessage, setCurrentMessage] = useState('');
  const [players, setPlayerNames] = useState(["dipshit", "dipshit2"]);

  useEffect(() => {

    socket.on('alert', (data) => {
      console.log('Alert from server: ' + data.message);
      alert(data.message);
    });

    socket.on('chat_client', (data) => {
      console.log('Received chat_client event from server');

      setChatMessages((prevMessages) => [
        ...prevMessages,
        { sender: data.senderName, message: data.message }
      ]);
    });

    socket.on('game_started', (data) => {
      console.log('Received game_started event from server');
      console.log(data);
    });

    socket.on('player_names', (data) => {
      console.log('Received player_names event from server');
      setPlayerNames(data.player_names);
      console.log(data);
    });

    return () => {
        socket.off('alert');
        socket.off('chat_client');
        socket.off('game_started');
        socket.off('player_names');
    };


  }, [socket]);
 
  // Function to handle sending a chat message
  const handleOutgoingChat = () => {
    if (currentMessage.trim() === '') return; // Do nothing if the message is empty

    console.log('Sending chat message:', currentMessage);
    
    // Emit the message to the server
    socket.emit('chat_server', { message: currentMessage, senderName: playerName });

    // Clear the input field
    setCurrentMessage('');
  };

  return (
    <div>
      <h1>Welcome to the Game, {playerName}!</h1>
      <p>Your game code is: {gameCode}</p>

      {/* Chat panel */}
      <div className="chat-container">
        <div className="chat-messages">
          {chatMessages.map((chat, index) => (
            <div key={index} className="chat-message">
              <strong>{chat.sender}: </strong> {chat.message}
            </div>
          ))}
        </div>
        
        <div className="chat-input-container">
          <input
            type="text"
            placeholder="Type your message..."
            value={currentMessage}
            onChange={(e) => setCurrentMessage(e.target.value)} // Update the current message state
            className="chat-input"
          />
          <button onClick={handleOutgoingChat} className="chat-button">Send</button>
        </div>
      </div>
      <div>
        <PlayerList players={players} />
      </div>
      {/* Development Console */}
      <div>
        <DevConsole />
      </div>
    </div>
  );
};
export default GamePage;