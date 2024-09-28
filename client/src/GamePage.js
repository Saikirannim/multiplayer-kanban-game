import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';

import PlayerList from './PlayerList';
import DevConsole from './DevConsole'; 
import ChatPanel from './ChatPanel';

const GamePage = () => {
  const { playerName, gameCode } = useParams(); // Access the route parameters
  const socket = useSocket();

  useEffect(() => {

    socket.on('alert', (data) => {
      console.log('Alert from server: ' + data.message);
      alert(data.message);
    });

    socket.on('game_started', (data) => {
      console.log('Received game_started event from server');
      console.log(data);
    });

    return () => {
        socket.off('alert');
        socket.off('game_started');
    };


  }, [socket]);

  return (
    <div>
      <h1>Welcome to the Game, {playerName}!</h1>
      <p>Your game code is: {gameCode}</p>

      <div>
        <ChatPanel />
      </div>

      <div>
        <PlayerList />
      </div>

      <div>
        <DevConsole />
      </div>
    </div>
  );
};
export default GamePage;