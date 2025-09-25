import React from 'react';
import './Accessibility.css';

const AccessibilityToolbar = ({ onSetTheme, onIncreaseText, onDecreaseText, onToggleLowLatency }) => {
  return (
    <div className="accessibility-toolbar">
      <button onClick={() => onSetTheme('dark')} title="Dark Mode">🌙</button>
      <button onClick={() => onSetTheme('light')} title="Light Mode">☀️</button>
      <button onClick={() => onSetTheme('high-contrast')} title="High Contrast">🎨</button>
      <hr />
      <button onClick={onIncreaseText} title="Increase Text Size">A+</button>
      <button onClick={onDecreaseText} title="Decrease Text Size">A-</button>
      {/* Optionally add a low-latency toggle button */}
      <button onClick={onToggleLowLatency} title="Toggle Low Latency">⏱️</button>
    </div>
  );
};

export default AccessibilityToolbar;
