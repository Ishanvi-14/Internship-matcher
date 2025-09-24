// src/components/RecommendationCard.js
import React from 'react';
import './Card.css'; // We'll create this CSS file next

const RecommendationCard = ({ internship }) => {
  return (
    <div className="card">
      <h3 className="card-title">{internship.title}</h3>
      <p className="card-company">{internship.company}</p>
      <div className="card-details">
        <span className="card-tag location">{internship.location}</span>
        <span className="card-tag sector">{internship.sector}</span>
      </div>
      <div className="card-skills">
        {internship.required_skills.map((skill, index) => (
          <span key={index} className="card-tag skill">{skill}</span>
        ))}
      </div>
    </div>
  );
};

export default RecommendationCard;