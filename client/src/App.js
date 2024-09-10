import React from 'react';
import { BrowserRouter as Router, Route, Routes, Switch } from 'react-router-dom';
import TitlePage from './TitlePage';  // Import TitlePage component

const App = () => {
  return (
    <Routes>
        {/* Define a route for the title page */}
        <Route path="/" element={<TitlePage />} />
    </Routes>
  );
};

export default App;