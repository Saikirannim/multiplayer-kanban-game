import './App.css';

import React, { useState, useEffect } from 'react';
import io from 'socket.io-client';

const socket = io();

const App = () => {
    // State variable to store player name
    const [playerName, setPlayerName] = useState('');

    // Manage socket events
    useEffect(() => {
        socket.on('alert', (data) => {
            console.log('Alert from server: ' + data.message);
            alert(data.message);
        });

        socket.on('badPlayerName', (data) => {
            console.log('Bad player name: ' + data.message);
            alert(data.message);
        });

        return () => {
            socket.off('alert');
            socket.off('badPlayerName');
        };
    }, []);

    /**
     * Sends a request to the server to set the player name provided it is not empty.
     * Further validation will be done on the server.
     * 
     * @returns {void}
     */
    const handleSetPlayerName = () => {
        if (playerName.trim() === '') {
            alert('Please enter a name');
            return;
        }

        // Emit player name to server
        socket.emit('requestSetPlayerName', { playerName });
    };

    return (
        <div>
            <h1>Welcome to PMBOKalypse</h1>
            <input
                type="text"
                placeholder="Enter your name"
                value={playerName}
                onChange={(e) => setPlayerName(e.target.value)} // Updates the playerName state on input change
            />
            <button onClick={handleSetPlayerName}>Continue</button>
        </div>
    );
};

export default App;
