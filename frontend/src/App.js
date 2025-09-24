// src/App.js
import React, { useState } from 'react';
import axios from 'axios';
import RecommendationCard from './components/RecommendationCard';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    skills: '',
    sector: 'IT', // Default value
    location: '',
  });
  const [recommendations, setRecommendations] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  // Handle form input changes
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
  };

  // Handle form submission
  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');
    setRecommendations([]);

    try {
      // API call to our Flask backend
      const response = await axios.post('http://127.0.0.1:5001/recommend', {
        skills: formData.skills.split(','), // Convert comma-separated string to array
        sector: formData.sector,
        location: formData.location,
      });
      setRecommendations(response.data);
    } catch (err) {
      setError('Could not fetch recommendations. Please try again later.');
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Internship Finder 🚀</h1>
        <p>Enter your details to find your perfect internship.</p>
      </header>

      <main>
        <form onSubmit={handleSubmit} className="profile-form">
          <div className="form-group">
            <label htmlFor="skills">Your Skills (comma separated)</label>
            <input
              type="text"
              id="skills"
              name="skills"
              value={formData.skills}
              onChange={handleChange}
              placeholder="e.g., Python, React, SEO"
              required
              aria-describedby="skills-help"
            />
            <small id="skills-help">Enter skills like JavaScript, Python, etc.</small>
          </div>

          <div className="form-group">
            <label htmlFor="sector">Interested Sector</label>
            <select id="sector" name="sector" value={formData.sector} onChange={handleChange}>
              <option value="IT">IT</option>
              <option value="Marketing">Marketing</option>
              <option value="Data Science">Data Science</option>
              <option value="Design">Design</option>
            </select>
          </div>
          
          <div className="form-group">
            <label htmlFor="location">Preferred Location</label>
            <input
              type="text"
              id="location"
              name="location"
              value={formData.location}
              onChange={handleChange}
              placeholder="e.g., Bangalore, Mumbai, Remote"
              required
            />
          </div>

          <button type="submit" disabled={isLoading}>
            {isLoading ? 'Searching...' : 'Find Internships'}
          </button>
        </form>
        
        <div className="results-section">
          <h2>Top Recommendations</h2>
          {error && <p className="error-message">{error}</p>}
          {recommendations.length > 0 ? (
            recommendations.map(internship => (
              <RecommendationCard key={internship.id} internship={internship} />
            ))
          ) : (
            !isLoading && <p>No recommendations yet. Fill the form to get started!</p>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;