import React, { useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';

import PlayerList from './PlayerList';
import DevConsole from './DevConsole'; 
import ChatPanel from './ChatPanel';

import PixiApp from './components/pixi/PixiApp';
import Bunny from './components/pixi/sprites/Bunny';
import Circle from './components/pixi/graphics/Circle';

const GamePage = () => {
  const { playerName, gameCode } = useParams(); // Access the route parameters
  const socket = useSocket();

  const pixiContainer = useRef(null);
  const pixiAppRef = useRef(null);

  useEffect(() => {
    // Initialize PixiApp
    const pixiApp = new PixiApp({
      width: window.innerWidth,
      height: window.innerHeight,
      backgroundColor: 0x1099bb,
    });

    // Append Pixi canvas to the container
    if (pixiContainer.current) {
      pixiContainer.current.appendChild(pixiApp.app.view);
    }

    // Store PixiApp instance
    pixiAppRef.current = pixiApp;

    // Cleanup on unmount
    return () => {
      pixiApp.destroy();
    };
  }, []);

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
      {/* Pixi.js Canvas Container */}
      <div
        ref={pixiContainer}
        style={{ width: '100%', height: '100%', overflow: 'hidden' }}
      />

        {/* Render Pixi Components */}
        {pixiAppRef.current && (
          <>
            <Bunny app={pixiAppRef.current.app} x={150} y={150} />
            <Circle app={pixiAppRef.current.app} x={450} y={450} radius={60} color={0x00ff00} />
          </>
        )}

    </div>
  );
};
export default GamePage;