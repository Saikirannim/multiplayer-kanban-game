import React from 'react';
import { Route, Routes } from 'react-router-dom';

import TitlePage from './TitlePage'; 
import Lobby from './Lobby'; 
import GamePage from './GamePage'; 

const App = () => {
  return (
    <Routes>
        <Route path="/" element={<TitlePage />} />
        <Route path="/lobby/:playerName" element={<Lobby />} />
        <Route path="/game/:playerName/:gameCode" element={<GamePage />} />
    </Routes>
  );
};

export default App;