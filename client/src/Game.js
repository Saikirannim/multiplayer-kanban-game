import React, { useEffect, useRef } from 'react'; //useState
import { useParams } from 'react-router-dom';
//import { useSocket } from './SocketContext';
import ChatPanel from './ChatPanel';
import './Game.css'; // Import the CSS file
import * as PIXI from 'pixi.js';

const Game = () => {
    const { playerName } = useParams(); // Access the route parameters //gameCode
    //const socket = useSocket();
    const pixiContainerRef = useRef(null); // Ref for the Pixi.js canvas
    const appRef = useRef(null);

    // Initialize Pixi.js
    useEffect(() => {
      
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

        }).catch((error) => {
          console.error("Error initializing Pixi.js application:", error);
        });
      
        return () => {
          app.destroy(true, { children: true });
          console.log("Pixi.js application destroyed");
        };
      
    }, []);

    return (
        <div className="game">
          <div ref={pixiContainerRef} className="pixi-container"></div>
    
          {/* Chat panel */}
          <ChatPanel playerName={playerName} />
    
        </div>
      );

};

export default Game