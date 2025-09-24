# backend/app.py
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --- Database Configuration ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///internships.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- 1. ENHANCED Internship Database Model ---
class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    company = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(50), nullable=False)
    sector = db.Column(db.String(50), nullable=False)
    required_skills = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500))
    # New fields
    duration_weeks = db.Column(db.Integer, nullable=False)
    internship_type = db.Column(db.String(20), nullable=False) # Remote, In-Person, Hybrid

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'company': self.company,
            'location': self.location,
            'sector': self.sector,
            'required_skills': self.required_skills.split(','),
            'description': self.description,
            'duration_weeks': self.duration_weeks,
            'internship_type': self.internship_type
        }

# --- Dummy Data Loader (Run once) ---
def add_dummy_data():
    with app.app_context():
        db.drop_all()
        db.create_all()
        internships = [
            Internship(title='Frontend Developer Intern', company='TechSolutions', location='Bangalore', sector='IT', required_skills='React,JavaScript,HTML,CSS', description='Work on our flagship product.', duration_weeks=12, internship_type='In-Person'),
            Internship(title='Backend Developer Intern', company='DataCorp', location='Pune', sector='IT', required_skills='Python,Flask,SQL', description='Help build our new API.', duration_weeks=8, internship_type='Hybrid'),
            Internship(title='Marketing Intern', company='MarketMinds', location='Mumbai', sector='Marketing', required_skills='SEO,Social Media', description='Join our vibrant marketing team.', duration_weeks=10, internship_type='In-Person'),
            Internship(title='Data Science Intern', company='AnalyticsHub', location='Bangalore', sector='Data Science', required_skills='Python,Pandas,ML', description='Analyse real-world datasets.', duration_weeks=12, internship_type='Remote'),
            Internship(title='UI/UX Design Intern', company='CreativeDesigns', location='Remote', sector='Design', required_skills='Figma,UI,UX', description='Design intuitive user interfaces.', duration_weeks=8, internship_type='Remote')
        ]
        db.session.bulk_save_objects(internships)
        db.session.commit()
        print("Database re-seeded with enhanced dummy data!")

# --- 2. SUPERCHARGED Matching Logic ---
def find_recommendations(candidate):
    all_internships = Internship.query.all()
    recommendations = []
    
    # Define a theoretical maximum score to calculate a percentage
    MAX_SCORE = 30 

    for intern in all_internships:
        score = 0
        reasons = []

        # Skill Match (High weight)
        candidate_skills = set(s.strip().lower() for s in candidate['skills'])
        internship_skills = set(s.strip().lower() for s in intern.required_skills.split(','))
        common_skills_count = len(candidate_skills.intersection(internship_skills))
        if common_skills_count > 0:
            score += common_skills_count * 3
            reasons.append(f"{common_skills_count} Skill(s) Matched")

        # Sector Match (Medium weight)
        if candidate['sector'].lower() == intern.sector.lower():
            score += 5
            reasons.append("Sector of Interest")
        
        # Internship Type Match
        if candidate['internship_type'].lower() == intern.internship_type.lower():
            score += 4
            reasons.append(f"{intern.internship_type} Preference")

        # Location Match
        if candidate['location'].lower() == intern.location.lower():
            score += 2
            reasons.append("Preferred Location")
        elif intern.location.lower() == 'remote' and candidate['internship_type'].lower() != 'in-person':
            score += 1 # Bonus for remote if not strictly in-person
        
        # Work Experience Bonus
        if int(candidate.get('work_experience_months', 0)) > 0:
            score += 2
            reasons.append("Work Experience Valued")

        # Calculate final percentage
        if score > 0:
            match_percentage = min(round((score / MAX_SCORE) * 100), 100)
            recommendations.append({
                'internship': intern.to_dict(),
                'match_score': match_percentage,
                'reasons': reasons
            })

    # Sort by score in descending order and return top 3
    sorted_recs = sorted(recommendations, key=lambda x: x['match_score'], reverse=True)
    return sorted_recs[:3]

# --- API Endpoint ---
@app.route('/recommend', methods=['POST'])
def recommend():
    candidate_profile = request.json
    recommendations = find_recommendations(candidate_profile)
    return jsonify(recommendations)

if __name__ == '__main__':
    add_dummy_data()
    app.run(debug=True, port=5001)