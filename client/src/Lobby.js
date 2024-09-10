import React from 'react';
import { useParams } from 'react-router-dom';

const LobbyPage = () => {
  
  const { playerName } = useParams(); // Get playerName from the URL


  return (
    <div>
      <h1>Welcome to the Lobby, {playerName}</h1>
      {/* Add more content for the lobby page here */}
    </div>
  );
};

export default LobbyPage;
