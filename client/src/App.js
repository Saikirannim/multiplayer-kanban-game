import React from 'react';
import { Route, Routes } from 'react-router-dom';

import TitlePage from './TitlePage'; 
import Lobby from './Lobby'; 
import GamePage from './GamePage'; 
import Game from './Game';

const App = () => {
  return (
    <Routes>
        <Route path="/" element={<TitlePage />} />
        <Route path="/lobby/:playerName" element={<Lobby />} />
        <Route path="/game/:playerName/:gameCode" element={<GamePage />} />
        <Route path="/game/:playerName/:gameCode/game" element={<Game />} />
    </Routes>
  );
};

export default App;