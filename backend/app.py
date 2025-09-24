# app.py
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Allow cross-origin requests

# --- Database Configuration ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///internships.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Internship Database Model ---
class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    company = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(50), nullable=False)
    sector = db.Column(db.String(50), nullable=False)
    required_skills = db.Column(db.String(200), nullable=False) # Storing skills as a comma-separated string for simplicity
    description = db.Column(db.String(500))

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'company': self.company,
            'location': self.location,
            'sector': self.sector,
            'required_skills': self.required_skills.split(','),
            'description': self.description
        }

# --- Dummy Data Loader (Run once) ---
def add_dummy_data():
    with app.app_context():
        db.drop_all() # Use with caution, deletes existing data
        db.create_all()
        internships = [
            Internship(title='Frontend Developer Intern', company='TechSolutions', location='Bangalore', sector='IT', required_skills='React,JavaScript,HTML,CSS', description='Work on our flagship product.'),
            Internship(title='Backend Developer Intern', company='DataCorp', location='Pune', sector='IT', required_skills='Python,Flask,SQL', description='Help build our new API.'),
            Internship(title='Marketing Intern', company='MarketMinds', location='Mumbai', sector='Marketing', required_skills='SEO,Social Media,Content Writing', description='Join our vibrant marketing team.'),
            Internship(title='Data Science Intern', company='AnalyticsHub', location='Bangalore', sector='Data Science', required_skills='Python,Pandas,ML', description='Analyse real-world datasets.'),
            Internship(title='UI/UX Design Intern', company='CreativeDesigns', location='Remote', sector='Design', required_skills='Figma,UI,UX', description='Design intuitive user interfaces.')
        ]
        db.session.bulk_save_objects(internships)
        db.session.commit()
        print("Database seeded with dummy data!")

# --- The Matching Logic (Rule-Based) ---
def find_recommendations(candidate_profile):
    all_internships = Internship.query.all()
    scored_internships = []

    for intern in all_internships:
        score = 0
        # 1. Skill Match (High weight)
        candidate_skills = set(s.strip().lower() for s in candidate_profile['skills'])
        internship_skills = set(s.strip().lower() for s in intern.required_skills.split(','))
        common_skills = candidate_skills.intersection(internship_skills)
        score += len(common_skills) * 3 # 3 points for each matching skill

        # 2. Sector Match (Medium weight)
        if candidate_profile['sector'].lower() == intern.sector.lower():
            score += 5 # 5 points for matching sector

        # 3. Location Match (Bonus points)
        if candidate_profile['location'].lower() == intern.location.lower():
            score += 2 # 2 points for exact location match
        elif intern.location.lower() == 'remote':
            score += 1 # 1 point if the job is remote

        if score > 0:
            scored_internships.append({'internship': intern.to_dict(), 'score': score})

    # Sort by score in descending order
    sorted_internships = sorted(scored_internships, key=lambda x: x['score'], reverse=True)
    
    # Return top 3-5 recommendations
    return [item['internship'] for item in sorted_internships[:4]]

# --- API Endpoint ---
@app.route('/recommend', methods=['POST'])
def recommend():
    candidate_profile = request.json
    recommendations = find_recommendations(candidate_profile)
    return jsonify(recommendations)

if __name__ == '__main__':
    add_dummy_data() # This will run only when you execute `python app.py`
    app.run(debug=True, port=5001) # Running on a different port than React