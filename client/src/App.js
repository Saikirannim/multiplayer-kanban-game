import React from 'react';
import { Route, Routes } from 'react-router-dom';

import TitlePage from './TitlePage'; 
import Lobby from './Lobby';  

const App = () => {
  return (
    <Routes>
        <Route path="/" element={<TitlePage />} />
        <Route path="/lobby/:playerName" element={<Lobby />} />
    </Routes>
  );
};

export default App;