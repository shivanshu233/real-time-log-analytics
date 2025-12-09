import React, { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './Dashboard'; // We'll create this next

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Real-time Log Analytics Dashboard</h1>
      </header>
      <main>
        <Dashboard />
      </main>
    </div>
  );
}

export default App;