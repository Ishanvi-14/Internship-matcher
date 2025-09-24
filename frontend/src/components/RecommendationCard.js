// src/components/RecommendationCard.js
import React from 'react';
import './Card.css';

const RecommendationCard = ({ internship, matchScore, reasons }) => {
  return (
    <div className="card">
      <div className="card-header">
        <div>
          <h3 className="card-title">{internship.title}</h3>
          <p className="card-company">{internship.company}</p>
        </div>
        <div className="match-score">
          {/* This inline style passes the score to the CSS for the gradient */}
          <div 
            className="score-circle" 
            style={{'--match-percent': `${matchScore * 3.6}deg`}}
          >
            <span>{matchScore}%</span>
          </div>
          <p>Match</p>
        </div>
      </div>
      
      <div className="card-tags">
        <span className="card-tag location">📍 {internship.location}</span>
        <span className="card-tag duration">⏳ {internship.duration_weeks} Weeks</span>
        <span className="card-tag type">🏢 {internship.internship_type}</span>
      </div>

      <div className="match-reasons">
        <h4>Why it's a match for you:</h4>
        <ul>
          {reasons.map((reason, index) => (
            <li key={index}>{reason}</li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default RecommendationCard;