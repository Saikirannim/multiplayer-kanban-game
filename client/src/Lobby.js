import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
import { useNavigate } from 'react-router-dom';  // Import the useNavigate hook

const LobbyPage = () => {
  
  const { playerName } = useParams(); // Get playerName from the URL
  const socket = useSocket();
  const navigate = useNavigate();  // Initialize the navigate hook
  const [gameCode, setGameCode] = useState(''); // State to store the game code

  /**
   * Sends a request to the server to create a new game.
   */
  const requestCreateGame = () => {
    console.log('Request: create_game');
    socket.emit('create_game');
  };

  /**
   * Sends a request to the server to join an existing game.
   */
  const requestJoinGame = () => {

    if (gameCode.trim() === '') {
      console.log('Game code is empty');
      alert('Please enter a game code');
      return;
    }

    console.log('Request: join_game');
    socket.emit('join_game', { game_code: gameCode });
  };

  useEffect(() => {

    /**
     * Sends a request to the server to join an existing game.
     */
    const requestJoinGameWithCode = (code) => {

      if (code.trim() === '') {
        console.log('Game code is empty');
        return;
      }

      console.log('Request: join_game');
      socket.emit('join_game', { game_code: code });
    };

    /**
     * Handles the response from the server when a player joins or creates a game.
     * The same process is followed for both creating and joining a game.
     */
    const handleJoinGame = (data) => {
      console.log('Response: join_game');

      var serverGameCode = data.game_code;

      console.log('Server Game code: ' + serverGameCode);
      console.log('Client Game code: ' + gameCode);

      // Client game code may be empty if the player has created a game.
      if (serverGameCode === '') {
        console.log('Server game code is empty');
        alert('Server game code is empty');
        return;
      }

      navigate('/game/' + playerName + '/' + serverGameCode);
    };

    socket.on('alert', (data) => {
      console.log('Alert from server: ' + data.message);
      alert(data.message);
    });

    socket.on('game_created', (data) => {
      console.log('Received game_created event from server');
      requestJoinGameWithCode(data.game_code);
    });

    socket.on('game_joined', (data) => {
      console.log('Received game_joined event from server');
      handleJoinGame(data);
    });

    return () => {
      socket.off('alert');
      socket.off('game_created');
      socket.off('game_joined');
    };


  }, [socket, gameCode, navigate, playerName]);

  return (
    <div>
      <h1>Welcome to the Lobby, {playerName}</h1>
      <button onClick={requestCreateGame}>Create Game</button>

      <textarea
        id="gameCode"
        placeholder="Enter game code"
        value={gameCode}
        onChange={(e) => setGameCode(e.target.value)} // Update game code state on input change
      ></textarea>

      <button onClick={requestJoinGame}>Join Game</button>

      {/* Add more content for the lobby page here */}
    </div>
  );
};

export default LobbyPage;
