import React, { useState, useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
//import PlayerList from './PlayerList';
//import DevConsole from './DevConsole'; // Import the Console component
import * as PIXI from 'pixi.js';
import './GamePage.css'; // Import the CSS file
import { RadioGroup, CheckBox } from '@pixi/ui'; 
import plannerImage from './assets/planner.png';
import developerImage from './assets/developer.png';
import testerImage from './assets/tester.png';
import deployerImage from './assets/deployer.png';

const GamePage = () => {
  const { playerName, gameCode } = useParams(); // Access the route parameters
  const socket = useSocket();
  const pixiContainerRef = useRef(null); // Ref for the Pixi.js canvas
  const textRef = useRef(null);
  const appRef = useRef(null);

  // State to manage the chat messages and the current message being typed
  const [chatMessages, setChatMessages] = useState([]);
  const [currentMessage, setCurrentMessage] = useState('');
  const [players, setPlayerNames] = useState([]);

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
      console.log('Players received from server:', data.player_names);
      setPlayerNames(data.player_names);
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

  // Initialize Pixi.js
    useEffect(() => {
      //const initPixi = async () => {
        //if (!players.length) {
        // console.log('Waiting for players to load...');
        // return;  // Skip rendering if players array is empty
      // }
        console.log("Initializing Pixi.js...");
        const app = new PIXI.Application();
        app.init({
          width: 800,
          height: 600,
          background: '#1099bb',
        }).then(() => {
          // Only access app.canvas after the initialization is complete
          console.log("Pixi.js application initialized:", app);

        appRef.current = app;
        if (pixiContainerRef.current) {
          pixiContainerRef.current.appendChild(app.canvas);
          console.log("Pixi.js canvas appended to the container");
        } else {
          console.error("pixiContainerRef.current is null");
        }

        const gameCodeText = new PIXI.Text({
          text: `Game Code: ${gameCode}`,
          style: { fontSize: 20, fill: '#ffffff' }
        });
        console.log("Created gameCodeText:", gameCodeText);
        gameCodeText.anchor.set(0, 0);
        gameCodeText.position.set(10, 10);
        app.stage.addChild(gameCodeText);

        const playerText = new PIXI.Text({
          text: 'Loading players...',
          style: { fontSize: 20, fill: '#ffffff' }
        });
        console.log("Created playerText:", playerText);
        playerText.anchor.set(0, 0);
        playerText.x = 10;
        playerText.y = 300;
        app.stage.addChild(playerText);

        textRef.current = playerText;

        // Define the roles for the checkboxes
      const roles = ['Planner', 'Developer', 'Tester', 'Deployer'];

      // Create a checkbox for each role with proper spacing
      const checkBoxes = roles.map((role) => {
        console.log(`Created checkbox for ${role}`);
        const checkbox = new CheckBox({
          style: {
            unchecked: new PIXI.Graphics().rect(0, 0, 20, 20).fill(0xD9EAD3),  // Use a solid color for unchecked state
            checked: new PIXI.Graphics().rect(0, 0, 20, 20).fill(0xFFFF00),      // Use a solid color for checked state
          },
          text:  `   ${role}   `,                   // Text for each checkbox
          textStyle: { fill: 0x000000, fontSize: 18 },
          textOffset: { x: 100, y: 0 },    // Space between the checkbox and text
          value: role,
          width: 250,                    // The value associated with this checkbox
        });

        console.log(`Created checkbox for ${role}`);

        return checkbox;
        });

      // Create the RadioGroup with the checkboxes
      const roleRadioGroup = new RadioGroup({
        items: checkBoxes,               // Add the checkboxes to the RadioGroup
        type: 'horizontal',              // Horizontal layout
        gap: 50,                         // Space between each checkbox
      });

      // Position the RadioGroup in the center of the screen
      roleRadioGroup.x = 50;
      roleRadioGroup.y = 500;

      app.stage.addChild(roleRadioGroup); // Add the radio group to the stage

      console.log("Added RadioGroup to the stage");


        // Image sprite that will display the image based on role selection
        let roleImage = new PIXI.Sprite(PIXI.Texture.EMPTY);
        roleImage.x = app.screen.width / 2;
        roleImage.y = 300;  // Adjust y-position as needed
        roleImage.anchor.set(0.5);

        // Set explicit size for visibility
        roleImage.width = 200; // Set appropriate width
        roleImage.height = 200; // Set appropriate height
        app.stage.addChild(roleImage);

        // Dictionary of images for each role
        const roleImages = {
          Planner: plannerImage,   // Replace with your image file path
          Developer: developerImage,
          Tester: testerImage,
          Deployer: deployerImage,
        };

        
        // Use PIXI.Assets for loading textures in Pixi.js 8.x
        const loadImage = async (trimmedVal, imagePath) => {
          try {
            const texture = await PIXI.Assets.load(imagePath);
            roleImage.texture = texture;
            console.log(`Image for ${trimmedVal} loaded: ${imagePath}`);
          } catch (error) {
            console.error(`Failed to load image for ${trimmedVal}: ${error}`);
          }
        };

        // Use the onChange.connect method for RadioGroup
        roleRadioGroup.onChange.connect((selectedItemID, selectedVal) => {
          console.log('Role Selected:', selectedItemID, selectedVal);

          // Load the corresponding image based on the selected role
          const trimmedVal = selectedVal.trim();
          const imagePath = roleImages[trimmedVal];

          if (imagePath) {
            loadImage(trimmedVal, imagePath);
          } else {
            console.log(`No image found for ${trimmedVal}`);
          }

        });
    
        
        }).catch((error) => {
          console.error("Error initializing Pixi.js application:", error);
        });
      
        return () => {
          app.destroy(true, { children: true });
          console.log("Pixi.js application destroyed");
        };
      //};
      //initPixi();
    }, [gameCode]);

  // New useEffect to update the player list when players change
  useEffect(() => {
    console.log("Players state updated:", players);
    if (textRef.current){
      console.log("Players: ", players); // Check players data
      console.log("Updating playerText with player names...");
      textRef.current.text = players.length > 0 ? players.join('\n') : 'No players connected';
      console.log("PlayerText updated:", textRef.current.text);
    } else{
      console.error("playerTextRef.current is null");
    }
  }, [players]);

  return (
    <div className="game-page">
      <div ref={pixiContainerRef} className="pixi-container"></div>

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
            onChange={(e) => setCurrentMessage(e.target.value)}
            className="chat-input"
          />
          <button onClick={handleOutgoingChat} className="chat-button">Send</button>
        </div>
      </div>
    </div>
  );
};

export default GamePage;
