import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext'; 
import { useNavigate } from 'react-router-dom';  
import * as PIXI from 'pixi.js';

const TitlePage = () => {
    const socket = useSocket(); 
    const navigate = useNavigate();  
    const [playerName, setPlayerName] = useState('');
    const pixiContainerRef = useRef(null);

    const handleSetPlayerName = () => {
        if (playerName.trim() === '') {
            alert('Please enter a name');
            return;
        }
        socket.emit('set_player_name', { 'player_name': playerName });
    };

    useEffect(() => {
        const handleSetPlayerNameResponse = (name) => {
            console.log('Player name set: ' + name);
            navigate('/lobby/' + name);
        };

        socket.on('alert', (data) => {
            console.log('Alert from server: ' + data.message);
            alert(data.message);
        });

        socket.on('player_name_set', (data) => {
            console.log('Received confirm_player_name event from server');
            handleSetPlayerNameResponse(data.player_name);
        });

        return () => {
            socket.off('alert');
            socket.off('player_name_set');
        };
    }, [socket, navigate]);

    // Initialize Pixi.js when the component mounts
    useEffect(() => {
        const initPixi = async () => {
            // Create a new Pixi Application
            const app = new PIXI.Application();

            try {
                // Ensure the application is initialized with options
                await app.init({
                    width: 1000,
                    height: 1000,
                    background: '#1099bb',
                    resizeTo: window
                });

                // Safely check if the canvas is available
                if (pixiContainerRef && app.canvas) {
                    pixiContainerRef.current.appendChild(app.canvas); // Append app.canvas instead of app.view
                } else {
                    if (!pixiContainerRef.current) console.error('Pixi container is not set.');
                    if (!pixiContainerRef) console.error('Pixi container is not set.');
                    if (!app.canvas) console.error('Canvas is not available.');
                    console.error('Canvas is not available or Pixi container is not set.');
                }
                const texture = await PIXI.Assets.load('https://pixijs.io/examples/examples/assets/bunny.png');
                const playerSprite =  new PIXI.Sprite(texture);
                
                playerSprite.anchor.set(0.5);
                playerSprite.x = app.screen.width / 2;
                playerSprite.y = app.screen.height / 2;
                app.stage.addChild(playerSprite);

                app.ticker.add(() => {
                    playerSprite.rotation += 0.01;
                });

                return () => {
                    app.destroy(true); // Clean up Pixi.js on component unmount
                };
            } catch (error) {
                console.error('Error initializing Pixi application:', error);
            }
        };

        initPixi(); // Initialize the Pixi app
    }, [pixiContainerRef]); // Dependency on pixiContainer

    return (
        <div>
            <h1>Welcome to PMBOKalypse</h1>
            <div>
                <input
                    type="text"
                    placeholder="Enter your name"
                    value={playerName}
                    onChange={(e) => setPlayerName(e.target.value)}
                />
                <button onClick={handleSetPlayerName}>Continue</button>
            </div>
            <div ref={pixiContainerRef}></div> {/* Use a callback ref */}
        </div>
    );
};

export default TitlePage;


