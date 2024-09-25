import './App.css';

import React, { useState, useEffect } from 'react';
import io from 'socket.io-client';
import { useSocket } from './SocketContext'; // Import the useSocket hook
import { useNavigate } from 'react-router-dom';  // Import the useNavigate hook


const TitlePage = () => {
    const socket = useSocket(); // Use the useSocket hook to get the socket instance
    const navigate = useNavigate();  // Initialize the navigate hook

    // State variable to store player name
    const [playerName, setPlayerName] = useState('');

    // Manage socket events
    useEffect(() => {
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
    }, [socket, handleSetPlayerNameResponse]);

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
        socket.emit('set_player_name', { 'player_name' : playerName });
    };
    
    const handleSetPlayerNameResponse = (name) => {
        console.log('Player name set: ' + name);
        navigate('/lobby/' + name);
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

export default TitlePage;
