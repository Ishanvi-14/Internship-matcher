// src/components/Header.js
import React from 'react';
import './Header.css'; // We'll create this CSS file next

const Header = ({ isLowLatency, onToggleLowLatency, onLanguageChange }) => {
  return (
    <header className="app-header">
      <div className="logo">Disha 🚀</div>
      <div className="controls">
        <div className="language-switcher">
          <button onClick={() => onLanguageChange('en')}>English</button>
          <button onClick={() => onLanguageChange('hi')}>हिन्दी</button>
          <button onClick={() => onLanguageChange('mr')}>मराठी</button>
        </div>
        <div className="low-latency-toggle">
          <label htmlFor="feather-mode">Feather Mode 🪶</label>
          <input
            type="checkbox"
            id="feather-mode"
            checked={isLowLatency}
            onChange={onToggleLowLatency}
          />
        </div>
      </div>
    </header>
  );
};

export default Header;