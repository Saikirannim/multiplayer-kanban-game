import React, { useState, useEffect } from 'react';
import { useSocket } from './SocketContext';

const PlayerList = () => {

  const [players, setPlayerNames] = useState(["dipshit", "dipshit2"]);
  const socket = useSocket();

  useEffect(() => {

    socket.on('player_names', (data) => {
      console.log('Received player_names event from server');
      setPlayerNames(data.player_names);
      console.log(data);
    });

    return () => {
        socket.off('player_names');
    };

  }, [socket]);

  return (
    <ul>
      {players.map((player, index) => (
        <li key={index}>{player}</li>
      ))}
    </ul>
  );
};

export default PlayerList;
