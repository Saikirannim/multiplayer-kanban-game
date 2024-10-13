import React, { useState, useEffect, useRef } from 'react';
import { useSocket } from './SocketContext'; 
import { useNavigate } from 'react-router-dom';  
import * as PIXI from 'pixi.js';
import { ButtonContainer, Input } from '@pixi/ui';  // Import Button and Input from pixi/ui

const TitlePage = () => {
    const socket = useSocket(); 
    const navigate = useNavigate();  
    const [playerName, setPlayerName] = useState('');
    const pixiContainerRef = useRef(null);
    const playerNameRef = useRef('');  // Create a ref to store playerName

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

            // Title Text
            const titleText = new PIXI.Text({
                text: 'Welcome to PMBOKalypse',
                style: {
                    fontFamily: 'Arial',
                    fontSize: 48,
                    fill: '#ffffff',
                    align: 'center',
                }
            });
            titleText.anchor.set(0.5);
            titleText.x = 400;  
            titleText.y = 100;
            app.stage.addChild(titleText);
            console.log(`Title text added at x=${titleText.x}, y=${titleText.y}`);
            
            const inputContainer = new PIXI.Container();
            // Input Field from @pixi/ui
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
                placeholder: 'Enter your name',
                value: playerName,
                padding: [10, 10, 10, 10],  // Padding for the input text
            });

            input.onChange.connect((value) => {
                //setPlayerName(value);
                playerNameRef.current = value;
                console.log('Player name set to:', value);
                console.log('Player name set to:', playerNameRef);
            });

            input.x = app.screen.width / 2 - 125;
            input.y = 300;
            inputContainer.addChild(input);
            app.stage.addChild(inputContainer);
            console.log(`Input field added at x=${input.x}, y=${input.y}`);
            
            const button = new ButtonContainer();
            button.enabled = true;

            // Button from @pixi/ui
            const buttonView = new PIXI.Graphics();
            buttonView.setStrokeStyle(4, 0xffffff);
            buttonView.roundRect(0, 0, 150, 50, 10);
            buttonView.fill(0xff0000);


            button.onPress.connect(() => {
                //console.log('Button Pressed');
                console.log('Button Pressed, playerName:', playerNameRef.current);
                if (playerNameRef.current.trim() === '') {
                    alert('Please enter a name');
                } else {
                    socket.emit('set_player_name', { 'player_name': playerNameRef.current });
                    setPlayerName(playerNameRef.current);
                    navigate('/lobby/' + playerNameRef.current);
                }
            });

            button.onDown.connect(() => console.log("Button Down"));
            button.onUp.connect(() => console.log("Button Up"));

            const buttonText = new PIXI.Text({
                text: 'Continue', 
                fontSize: 24,
                fill: 0xffffff,
            });

            buttonText.anchor.set(0.5);
            buttonText.position.set(75, 25);
            //buttonText.x = buttonText.width / 2;
            //buttonText.y = buttonText.height / 2;

            buttonView.addChild(buttonText);
            button.addChild(buttonView);

            button.x = app.screen.width / 2 - button.width / 2;
            button.y = 400;
            //buttonContainer.addChild(button);
            app.stage.addChild(button);
            console.log(`Button added at x=${button.x}, y=${button.y}`);

            return () => {
                app.destroy(true); 
            };
        };

        initPixi(); 
    }, [playerName, socket, navigate, setPlayerName]);

    // Log playerName when it changes
   


    return (
        <div>
            <div ref={pixiContainerRef}></div>
        </div>
    );
};

export default TitlePage;
