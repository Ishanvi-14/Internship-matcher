import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';
import Header from './components/Header';
import AccessibilityToolbar from './components/AccessibilityToolbar';
import RecommendationCard from './components/RecommendationCard';
import LoginPage from './components/LoginPage';
import RegisterPage from './components/RegisterPage';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';

// Translations for language switching
const translations = {
  en: {
    title: "Find Your Perfect Internship",
    subtitle: "Fill in your details and let our AI find the best opportunities for you.",
    skillsLabel: "Your Skills (comma separated)",
    locationLabel: "Preferred Location",
    sectorLabel: "Interested Sector",
    typeLabel: "Internship Type",
    expLabel: "Work Experience (Months)",
    buttonText: "Find My Match",
    resultsTitle: "Your Top Recommendations",
    searchingText: "Searching...",
    analyzingText: "Analyzing your profile..."
  },
  hi: {
    title: "अपनी उत्तम इंटर्नशिप खोजें",
    subtitle: "अपना विवरण भरें और हमारे AI को आपके लिए सर्वोत्तम अवसर खोजने दें।",
    skillsLabel: "आपके कौशल (अल्पविराम से अलग)",
    locationLabel: "पसंदीदा स्थान",
    sectorLabel: "इच्छुक क्षेत्र",
    typeLabel: "इंटर्नशिप का प्रकार",
    expLabel: "कार्य अनुभव (महीने)",
    buttonText: "मेरा मैच ढूंढें",
    resultsTitle: "आपकी शीर्ष सिफारिशें",
    searchingText: "खोज कर रहा है...",
    analyzingText: "आपकी प्रोफ़ाइल का विश्लेषण हो रहा है..."
  },
  mr: {
    title: "तुमची योग्य इंटर्नशिप शोधा",
    subtitle: "तुमचे तपशील भरा आणि आमच्या AI ला तुमच्यासाठी सर्वोत्तम संधी शोधू द्या.",
    skillsLabel: "तुमची कौशल्ये (स्वल्पविरामाने वेगळी)",
    locationLabel: "पसंतीचे ठिकाण",
    sectorLabel: "इच्छित क्षेत्र",
    typeLabel: "इंटर्नशिपचा प्रकार",
    expLabel: "कामाचा अनुभव (महिने)",
    buttonText: "माझा सामना शोधा",
    resultsTitle: "तुमच्या शीर्ष शिफारसी",
    searchingText: "शोधत आहे...",
    analyzingText: "तुमच्या प्रोफाइलचे विश्लेषण करत आहे..."
  }
};

// InternshipFinder component
const InternshipFinder = ({ text, recommendations, isLoading, error, handleSubmit, handleChange, formData }) => (
  <div className="App">
    <header className="hero">
      <h1>{text.title}</h1>
      <p>{text.subtitle}</p>
    </header>
    <main>
      <form onSubmit={handleSubmit} className="profile-form">
        <div className="form-grid">
          <div className="form-group">
            <label htmlFor="skills">{text.skillsLabel}</label>
            <input
              type="text"
              id="skills"
              name="skills"
              value={formData.skills}
              onChange={handleChange}
              required
              placeholder="e.g., Python, React, SEO"
            />
          </div>
          <div className="form-group">
            <label htmlFor="location">{text.locationLabel}</label>
            <input
              type="text"
              id="location"
              name="location"
              value={formData.location}
              onChange={handleChange}
              required
              placeholder="e.g., Bangalore, Mumbai, Remote"
            />
          </div>
          <div className="form-group">
            <label htmlFor="sector">{text.sectorLabel}</label>
            <select id="sector" name="sector" value={formData.sector} onChange={handleChange}>
              <option value="IT">IT</option>
              <option value="Marketing">Marketing</option>
              <option value="Data Science">Data Science</option>
              <option value="Design">Design</option>
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="internship_type">{text.typeLabel}</label>
            <select id="internship_type" name="internship_type" value={formData.internship_type} onChange={handleChange}>
              <option value="Remote">Remote</option>
              <option value="Hybrid">Hybrid</option>
              <option value="In-Person">In-Person</option>
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="work_experience_months">{text.expLabel}</label>
            <input
              type="number"
              id="work_experience_months"
              name="work_experience_months"
              min="0"
              value={formData.work_experience_months}
              onChange={handleChange}
            />
          </div>
        </div>
        <button type="submit" disabled={isLoading}>
          {isLoading ? text.searchingText : text.buttonText}
        </button>
      </form>

      <div className="results-section">
        <h2>{text.resultsTitle}</h2>
        {isLoading && <p>{text.analyzingText}</p>}
        {error && <p className="error-message">{error}</p>}
        {recommendations.length > 0 && recommendations.map((rec) => (
          <RecommendationCard key={rec.internship.id} internship={rec.internship} matchScore={rec.match_score} reasons={rec.reasons} />
        ))}
      </div>
    </main>
  </div>
);

function App() {
  const [formData, setFormData] = useState({ skills: '', sector: 'IT', location: '', work_experience_months: 0, internship_type: 'Remote' });
  const [recommendations, setRecommendations] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  
  const [theme, setTheme] = useState(localStorage.getItem('theme') || 'nebula');
  const [fontSize, setFontSize] = useState(1);
  const [language, setLanguage] = useState('en');
  const [user, setUser] = useState(localStorage.getItem('username') || null);
  const [isLowLatency, setIsLowLatency] = useState(false);

  useEffect(() => {
    const root = document.documentElement;
    root.setAttribute('data-theme', theme);
    root.style.fontSize = `${fontSize}em`;

    if (isLowLatency) {
      root.classList.add('low-latency');
    } else {
      root.classList.remove('low-latency');
    }
    localStorage.setItem('theme', theme); // Store the selected theme
  }, [theme, isLowLatency, fontSize]);

  const handleLogin = (username) => {
    setUser(username);
    localStorage.setItem('username', username);
  };

  const handleLogout = () => {
    setUser(null);
    localStorage.removeItem('username');
  };

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setRecommendations([]);
    setError('');
    try {
      const response = await axios.post('http://127.0.0.1:5001/recommend', formData);
      setRecommendations(response.data);
    } catch (err) {
      setError('Could not fetch recommendations.');
    } finally {
      setIsLoading(false);
    }
  };

  const text = translations[language];

  return (
    <Router>
      {user && (
        <>
          <Header onLanguageChange={setLanguage} onLogout={handleLogout} username={user} />
          <AccessibilityToolbar
            onSetTheme={setTheme}   // This is where you toggle themes
            onIncreaseText={() => setFontSize((p) => p * 1.1)}
            onDecreaseText={() => setFontSize((p) => p / 1.1)}
            onToggleLowLatency={() => setIsLowLatency(!isLowLatency)}
          />
        </>
      )}
      <Routes>
        <Route path="/login" element={!user ? <LoginPage onLogin={handleLogin} /> : <Navigate to="/" />} />
        <Route path="/register" element={!user ? <RegisterPage /> : <Navigate to="/" />} />
        <Route path="/" element={user ? <InternshipFinder text={text} recommendations={recommendations} isLoading={isLoading} error={error} handleSubmit={handleSubmit} handleChange={handleChange} formData={formData} /> : <Navigate to="/login" />} />
      </Routes>
    </Router>
  );
}

export default App;