import React, { useState, useEffect, useRef, useCallback } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
import { useNavigate } from 'react-router-dom';
import * as PIXI from 'pixi.js';
import { ButtonContainer, Input } from '@pixi/ui';  // Import Button and Input from pixi/ui
import background from './assets/BACK copy.png';

const LobbyPage = () => {
  const { playerName } = useParams();
  const socket = useSocket();
  const navigate = useNavigate();  
  const [gameCode, setGameCode] = useState('');
  const pixiContainerRef = useRef(null);
  const gameCodeRef = useRef('');  // Create a ref to store playerName

  // Request to create a new game
  const requestCreateGame = useCallback(() => {
    console.log('Request: create_game');
    socket.emit('create_game');
  }, [socket]);

  // Request to join an existing game
  const requestJoinGame = useCallback(() => {
    if (gameCodeRef.current.trim() === '') {
      console.log('Game code is empty');
      alert('Please enter a game code');
      return;
    }
    console.log('Request: join_game');
    socket.emit('join_game', { game_code: gameCodeRef.current });
  }, [socket]);

  // Initialize socket handlers
  useEffect(() => {
    const requestJoinGameWithCode = (code) => {
      if (code.trim() === '') return;
      socket.emit('join_game', { game_code: code });
    };

    const handleJoinGame = (data) => {
      if (data.game_code === '') return alert('Server game code is empty');
      navigate(`/game/${playerName}/${data.game_code}`);
    };

    socket.on('alert', (data) => {
      console.log('Alert from server: ' + data.message);
      alert(data.message);
    });
    socket.on('game_created', (data) => {
      console.log('Received game_created event from server');
      requestJoinGameWithCode(data.game_code)
    });
    socket.on('game_joined', (data) => {
      console.log('Received game_joined event from server');
      handleJoinGame(data);
    });

    return () => {
      socket.off('game_created');
      socket.off('game_joined');
      socket.off('alert');
    };
  }, [socket, navigate, playerName]);

  // Initialize Pixi.js and render UI
  useEffect(() => {
    const initPixi = async () => {
      if (pixiContainerRef.current.children.length > 0) {
        console.log("Pixi app already initialized, skipping re-initialization.");
        return;
      }

      const app = new PIXI.Application();
      await app.init({
        width: 800,
        height: 600,
        background: '#1099bb',
      });
      pixiContainerRef.current.appendChild(app.canvas);

       // Load the background first and add it to the stage
       const backgroundTexture = await PIXI.Assets.load(background);
       const backgroundSprite = new PIXI.Sprite(backgroundTexture);

       // Set background to fill the screen
       backgroundSprite.width = app.screen.width;
       backgroundSprite.height = app.screen.height;
       app.stage.addChild(backgroundSprite); // Add the background first

      const titleText = new PIXI.Text({
        text: `Welcome to the Lobby, ${playerName}`,
        style: { fontSize: 48, fill: '#ffffff', fontFamily: 'Pixeboy'}
      });
      titleText.anchor.set(0.5);
      titleText.position.set(400, 100);
      app.stage.addChild(titleText);

      const input = new Input({
        bg: new PIXI.Graphics()
            .fill(0x000000) // Border color
            .roundRect(0, 0, 250, 50, 10) // Outer rounded rect with border
            .fill(0x000000) // Border color
            .fill(0xffffff) // Background color
            .roundRect(2, 2, 246, 46, 8) // Inner rounded rect for input field,
            .fill(0xffffff), // Background color
        textStyle: {
            fill: 0x000000,
            fontSize: 24,
            fontWeight: 'bold',
        },
        placeholder: 'Enter Game Code',
        value: gameCode,
        padding: [10, 10, 10, 10],  // Padding for the input text
      });
      input.onChange.connect((value) => {
        gameCodeRef.current = value;
        //setGameCode(gameCodeRef.current);
        console.log('Game Code set to:', value);
        console.log('Game Code set to:', gameCodeRef);
      });
      input.position.set(275, 300);
      app.stage.addChild(input);

      const createGameButton = new ButtonContainer();
      createGameButton.enabled = true;
      createGameButton.onPress.connect(requestCreateGame);
      const createGameGraphics = new PIXI.Graphics();
      createGameGraphics.setStrokeStyle(2, 0xffffff);
      createGameGraphics.roundRect(0, 0, 150, 50, 10);
      createGameGraphics.fill(0x00ff00);
      const createGameText = new PIXI.Text({ 
        text: 'Create Game',
        style: { fill: '#fff', fontSize: 24, fontFamily: 'Pixeboy' }
      });
      createGameText.anchor.set(0.5);
      createGameText.position.set(75, 25);
      createGameGraphics.addChild(createGameText);
      createGameButton.addChild(createGameGraphics);
      createGameButton.position.set(325, 400);
      app.stage.addChild(createGameButton);

      const joinGameButton = new ButtonContainer();
      joinGameButton.enabled = true;
      //joinGameButton.onPress.connect(requestJoinGame);
      joinGameButton.onPress.connect(() => {
        setGameCode(gameCodeRef.current);
        requestJoinGame();
    });
      const joinGameGraphics = new PIXI.Graphics();
      joinGameGraphics.setStrokeStyle(2, 0xffffff);
      joinGameGraphics.roundRect(0, 0, 150, 50, 10);
      joinGameGraphics.fill(0xff0000);
      //const joinGameText = new PIXI.Text('Join Game', { fill: '#fff', fontSize: 24 });
      const joinGameText = new PIXI.Text({ 
        text: 'Join Game',
        style: { fill: '#fff', fontSize: 24, fontFamily: 'Pixeboy' }
      });
      joinGameText.anchor.set(0.5);
      joinGameText.position.set(75, 25);
      joinGameGraphics.addChild(joinGameText);
      joinGameButton.addChild(joinGameGraphics);
      joinGameButton.position.set(325, 500);
      app.stage.addChild(joinGameButton);

      return () => app.destroy(true);
    };
    initPixi();
  }, [playerName, gameCode, requestCreateGame, requestJoinGame]);

  return <div ref={pixiContainerRef}></div>;
};

export default LobbyPage;
