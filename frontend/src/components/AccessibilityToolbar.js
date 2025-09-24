// src/components/AccessibilityToolbar.js
import React from 'react';
import './Accessibility.css';

const AccessibilityToolbar = ({ onSetTheme, onIncreaseText, onDecreaseText }) => {
  return (
    <div className="accessibility-toolbar">
      <button onClick={() => onSetTheme('dark')} title="Dark Mode">🌙</button>
      <button onClick={() => onSetTheme('light')} title="Light Mode">☀️</button>
      <button onClick={() => onSetTheme('contrast')} title="High Contrast">🎨</button>
      <hr />
      <button onClick={onIncreaseText} title="Increase Text Size">A+</button>
      <button onClick={onDecreaseText} title="Decrease Text Size">A-</button>
    </div>
  );
};

export default AccessibilityToolbar;