import React, { useState, useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
import ChatPanel from './ChatPanel';
import { useNavigate } from 'react-router-dom';
import * as PIXI from 'pixi.js';
import './GamePage.css'; // Import the CSS file
import { RadioGroup, CheckBox } from '@pixi/ui'; 
import plannerImage from './assets/planner.png';
import developerImage from './assets/developer.png';
import testerImage from './assets/tester.png';
import deployerImage from './assets/deployer.png';
import background from './assets/BACK copy.png';

const GamePage = () => {
  const { playerName, gameCode } = useParams(); // Access the route parameters
  const socket = useSocket();
  const navigate = useNavigate();
  const pixiContainerRef = useRef(null); // Ref for the Pixi.js canvas
  const textRef = useRef(null);
  const appRef = useRef(null);
  const readyButtonRef = useRef(null); // Ref for the Ready button

  const [players, setPlayerNames] = useState([]);
  const [isReady, setIsReady] = useState(false);
  const [isAppInitialized, setIsAppInitialized] = useState(false);
  const [assetsLoaded, setAssetsLoaded] = useState(false); // State for tracking assets load status
  //const [startGame, setStartGame] = useState(false);

  useEffect(() => {
    socket.on('alert', (data) => {
      console.log('Alert from server: ' + data.message);
      alert(data.message);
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

    socket.on('player_ready_changed', (data) => {
      console.log('Received player_ready_changed event from server:', data);

      if(data.player_name === playerName){
        setIsReady(data.ready);
        console.log(`${data.player_name} readiness updated to: ${data.ready}`);
      }
    });

    socket.on('players_ready', (data) =>{
      console.log('Received all players ready state: ', data);
      //setStartGame(data);
      if (data.ready){
        console.log("Navigate to actual game page");
        navigate(`/game/${playerName}/${gameCode}/game`);
      }else{
        console.log("All players need to be ready")
      }

    });

    socket.on('player_role_set', (data) =>{
      console.log('Received player role is set: ', data.role);

    });

    return () => {
      socket.off('alert');
      socket.off('game_started');
      socket.off('player_names');
      socket.off('player_ready_changed');
      socket.off('player_ready');
      socket.off('player_role_set');
    };
  }, [socket, playerName, gameCode, navigate]);

  // First useEffect: Preload assets
  useEffect(() => {
    console.log("Preloading assets...");

    PIXI.Assets.load([background, plannerImage, developerImage, testerImage, deployerImage])
      .then(() => {
        console.log("Assets preloaded successfully");
        setAssetsLoaded(true); // Set the state to indicate that assets are loaded
      })
      .catch((error) => {
        console.error("Error preloading assets:", error);
      });
  }, []); // Empty dependency array to preload assets only once

  // Initialize Pixi.js
    useEffect(() => {
      

      if (!assetsLoaded) {
        console.log("Assets are not loaded yet. Waiting for them to load.");
        return; // If assets are not loaded, don't initialize Pixi.js
      }
  
      console.log("Initializing Pixi.js after assets are loaded...");
        //console.log("Initializing Pixi.js...");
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

            // Add the preloaded background image FIRST
        const backgroundTexture = PIXI.Assets.get(background); // Use the preloaded texture
        const backgroundSprite = new PIXI.Sprite(backgroundTexture);

        backgroundSprite.width = app.screen.width;
        backgroundSprite.height = app.screen.height;
        app.stage.addChildAt(backgroundSprite, 0); // Ensure background is added at index 0 (bottom layer)
        console.log("Background added first.");

        const gameCodeText = new PIXI.Text({
          text: `Game Code: ${gameCode}`,
          style: { fontSize: 25, fill: '#ffffff', fontFamily: 'Pixeboy' }
        });
        console.log("Created gameCodeText:", gameCodeText);
        gameCodeText.anchor.set(0, 0);
        gameCodeText.position.set(10, 10);
        app.stage.addChild(gameCodeText);

        const titleText = new PIXI.Text({
          text: `Role Selection`,
          style: { fontSize: 48, fill: '#ffffff', fontFamily: 'Pixeboy' }
        });
        console.log("Created titleText");
        titleText.anchor.set(0.5);
        titleText.position.set(400, 20);
        app.stage.addChild(titleText);

        const startButton = new PIXI.Graphics();
        startButton.rect(0, 0, 150, 50); // Size of the button
        startButton.fill(0x00ff00); // Green color for the button
        startButton.x = 630; // Bottom left corner positioning
        startButton.y = app.screen.height - 70;

        // Add interactive text to the button
        //const readyText = new PIXI.Text("Ready Up", { fontSize: 18, fill: '#ffffff' });
        const startText = new PIXI.Text({
          text: 'Start Game',
          style: { fontSize: 25, fill: '#ffffff',fontFamily: 'Pixeboy' }
        });
        startText.anchor.set(0.5);
        startText.x = startButton.width / 2;
        startText.y = startButton.height / 2;
        startButton.addChild(startText);

        // Make the button interactive
        startButton.interactive = true;
        startButton.buttonMode = true;

        // Ready button click event
        startButton.on('pointerdown', () => {
          console.log("Start button clicked!");
          socket.emit('all_players_ready'); // Emit all players ready to the server
          //navigate(`/game/${playerName}/${gameCode}/game`);
          
        });

        app.stage.addChild(startButton); // Add the button to the Pixi stage

        const playerText = new PIXI.Text({
          text: 'Loading players...',
          style: { fontSize: 20, fill: '#ffffff', fontFamily: 'Pixeboy'  }
        });
        console.log("Created playerText:", playerText);
        playerText.anchor.set(0, 0);
        playerText.x = 10;
        playerText.y = 300;
        app.stage.addChild(playerText);

        //textRef.current = playerText;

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
          text:  `     ${role}       `,                   // Text for each checkbox
          //textStyle: { fill: 0xffffff, fontSize: 18, fontFamily: 'Pixeboy'},
          //textOffset: { x: 100, y: 0 },    // Space between the checkbox and text
          value: role,
          width: 250,                    // The value associated with this checkbox
        });

        console.log(`Created checkbox for ${role}`);

        checkbox.children.forEach((child) => {
          if (child instanceof PIXI.Text) {
            child.style.fill = 0xffffff;
            child.style.fontSize = 25;
            child.style.fontFamily = 'Pixeboy';
            //child.position.set(50, 0);
            console.log(`Text style updated for ${role}`);
          }
        });

        console.log('Text style applied to checkbox:', checkbox.text.style);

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
      roleRadioGroup.y = 450;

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

        // Function to load the initial image (Planner)
        const loadInitialImage = async () => {
          const texture = await PIXI.Assets.load(plannerImage);
          roleImage.texture = texture;
          console.log("Initial Planner image loaded");
        };

        // Load the initial "Planner" image
        loadInitialImage();

        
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
          socket.emit('set_player_role', {role: selectedVal.trim()});
          

          // Load the corresponding image based on the selected role
          const trimmedVal = selectedVal.trim();
          const imagePath = roleImages[trimmedVal];

          if (imagePath) {
            loadImage(trimmedVal, imagePath);
          } else {
            console.log(`No image found for ${trimmedVal}`);
          }

        });
        textRef.current = playerText;
        setIsAppInitialized(true);
        }).catch((error) => {
          console.error("Error initializing Pixi.js application:", error);
        });
      
        return () => {
          app.destroy(true, { children: true });
          console.log("Pixi.js application destroyed");
        };
      
    }, [gameCode, socket, assetsLoaded, playerName, navigate]);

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

  // Render and update the Ready button based on the Pixi app initialization
  useEffect(() => {
    if (!isAppInitialized || !appRef.current) {
      console.log("Pixi.js app is not yet initialized.");
      return; // Do nothing if the Pixi app isn't initialized yet
    }

    const app = appRef.current;

    if (!readyButtonRef.current) {
      // Create the Ready button
      const readyButton = new PIXI.Graphics();
      readyButton.rect(0, 0, 150, 50);
      readyButton.fill(0x00ff00); // Green if ready, red if not
      readyButton.x = 20;
      readyButton.y = app.screen.height - 70;

      const readyText = new PIXI.Text({
        text:'Ready Up', //toggle text
        style: { fontSize: 25, fill: '#ffffff', fontFamily: 'Pixeboy'  }
      });
      readyText.anchor.set(0.5);
      readyText.x = readyButton.width / 2;
      readyText.y = readyButton.height / 2;
      readyButton.addChild(readyText);

      readyButton.interactive = true;
      readyButton.buttonMode = true;

      readyButton.on('pointerdown', () => {
        setIsReady((prevIsReady) => {
          const newReadyState = !prevIsReady;
          console.log("Ready Up button clicked!");
          
          console.log(`Sent to server: ${newReadyState}`);
          socket.emit('player_ready_status', { ready: newReadyState });
          console.log(`${playerName} readiness updated to: ${newReadyState}`);
          readyButton.clear();
          readyButton.fill(newReadyState ? 0xff0000 : 0x00ff00); // Green if ready, red if not
          readyText.text = newReadyState ? 'Cancel Ready' : 'Ready Up'; //toggle text
          return newReadyState; // Return the new state
        });
      });

      app.stage.addChild(readyButton);
      readyButtonRef.current = readyButton;
    } else {
      // Update the button color and text if the ready state changes
      readyButtonRef.current.clear();
      readyButtonRef.current.rect(0, 0, 150, 50);
      readyButtonRef.current.fill(isReady ? 0xff0000 : 0x00ff00);
      const readyText = readyButtonRef.current.children[0];
      readyText.text = isReady ? 'Cancel Ready' : 'Ready Up';
    }
  }, [isAppInitialized, isReady, playerName, socket]);

  return (
    <div className="game-page">
      <div ref={pixiContainerRef} className="pixi-container-page"></div>

      {/* Chat panel */}
      <ChatPanel playerName={playerName} />

    </div>
  );
};

export default GamePage;
