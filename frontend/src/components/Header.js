// src/components/Header.js
import React from 'react';
import './Header.css'; // Ensure CSS is properly set up for the new layout

const Header = ({ onLanguageChange, username, onLogout }) => {
  return (
    <header className="app-header">
      <div className="logo">Disha 🚀</div>
      <div className="controls">
        <div className="language-switcher">
          <button onClick={() => onLanguageChange('en')}>English</button>
          <button onClick={() => onLanguageChange('hi')}>हिन्दी</button>
          <button onClick={() => onLanguageChange('mr')}>मराठी</button>
        </div>
        <div className="user-info">
          {username && (
            <>
              <span>Welcome, {username}!</span>
              <button onClick={onLogout} className="logout-button">Logout</button>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;