import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext'; 
import { useNavigate } from 'react-router-dom';  
import * as PIXI from 'pixi.js';
import { Input } from '@pixi/ui';  // Import Button and Input from pixi/ui

// Import images as modules
import prehoverImage from './assets/ContinuePreHover.png';
import hoverImage from './assets/ContinuePostHover.png';
import background from './assets/back.png';


const TitlePage = () => {
    const socket = useSocket(); 
    const navigate = useNavigate();  
    const [playerName, setPlayerName] = useState('');
    const pixiContainerRef = useRef(null);
    const playerNameRef = useRef('');  // Create a ref to store playerName
    const appRef = useRef(null); 
    

    useEffect(() => {
        const initPixi = async () => {
            console.log("Initializing Pixi application...");

            const app = new PIXI.Application();
            await app.init({
                width: 800,
                height: 600,
                background: '#1099bb',
            });

            if (pixiContainerRef.current && app.canvas) {
                console.log('App canvas is being appended to the container.');
                pixiContainerRef.current.appendChild(app.canvas);
            } else {
                console.error('Pixi container or canvas not available');
            }
            appRef.current = app;

            // Load the background first and add it to the stage
            const backgroundTexture = await PIXI.Assets.load(background);
            const backgroundSprite = new PIXI.Sprite(backgroundTexture);

            // Set background to fill the screen
            backgroundSprite.width = app.screen.width;
            backgroundSprite.height = app.screen.height;
            app.stage.addChild(backgroundSprite); // Add the background first

            // // Add the title text after background
            // document.fonts.ready.then(() => {
            //     const titleText = new PIXI.Text('Welcome to PMBOKalypse', {
            //         fontFamily: 'Pixeboy',  // Custom font
            //         fontSize: 48,
            //         fill: '#ffffff',
            //         align: 'center',
            //     });
            //     titleText.anchor.set(0.5);
            //     titleText.x = app.screen.width / 2;
            //     titleText.y = 100;
            //     app.stage.addChild(titleText);
            //     console.log(`Title text added at x=${titleText.x}, y=${titleText.y}`);
            // });

            // Input Field from @pixi/ui
            const input = new Input({
                bg: new PIXI.Graphics()
                    .beginFill(0xffffff)
                    .drawRoundedRect(0, 0, 250, 50, 10)
                    .endFill(),
                textStyle: {
                    fill: 0x000000,
                    fontSize: 24,
                    fontWeight: 'bold',
                },
                placeholder: 'Enter your name',
                value: playerName,
                padding: [10, 10, 10, 10],  // Padding for the input text
            });

            input.onChange.connect((value) => {
                playerNameRef.current = value;
                console.log('Player name set to:', value);
            });

            input.x = app.screen.width / 2 - 125;
            input.y = 300;
            app.stage.addChild(input);
            console.log(`Input field added at x=${input.x}, y=${input.y}`);

            // Load both default and hover images asynchronously
            const [defaultTexture, hoverTexture] = await Promise.all([
                PIXI.Assets.load(prehoverImage), // Load default image
                PIXI.Assets.load(hoverImage)     // Load hover image
            ]);

            // Create a sprite using the default texture
            const buttonSprite = new PIXI.Sprite(defaultTexture);

            // Set button interactive properties
            buttonSprite.interactive = true;
            buttonSprite.buttonMode = true;
            buttonSprite.cursor = 'pointer';

            // Handle hover (pointerover) - switch to hover texture
            buttonSprite.on('pointerover', () => {
                buttonSprite.texture = hoverTexture;
                console.log('Hovered over button, texture switched to hover.');
            });

            // Handle un-hover (pointerout) - switch back to default texture
            buttonSprite.on('pointerout', () => {
                buttonSprite.texture = defaultTexture;
                console.log('Mouse left button, texture switched back to default.');
            });

            buttonSprite.on('pointerdown', () => {
                console.log('Button Pressed, playerName:', playerNameRef.current);

                if (playerNameRef.current.trim() === '') {
                    alert('Please enter a name');
                } else {
                    socket.emit('set_player_name', { 'player_name': playerNameRef.current });
                    setPlayerName(playerNameRef.current);
                    navigate('/lobby/' + playerNameRef.current);
                }
            });

            buttonSprite.x = app.screen.width / 2 - buttonSprite.width / 2;
            buttonSprite.y = 400;

            app.stage.addChild(buttonSprite);
            console.log(`Button added at x=${buttonSprite.x}, y=${buttonSprite.y}`);

            return () => {
                buttonSprite.off('pointerover'); // Remove the listener
                buttonSprite.off('pointerout');   // Remove the listener
                if (app) {
                    app.destroy(true, { children: true }); // Destroy the Pixi application
                }
            };
        };

        initPixi(); 

         // Cleanup on unmount
         return () => {
            if (appRef.current) {
                appRef.current.destroy(true, { children: true });
            }
        };
    }, [socket, navigate, setPlayerName, playerName]);

    return (
        <div>
            <div ref={pixiContainerRef}></div>
        </div>
    );
};

export default TitlePage;

