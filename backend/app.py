# backend/app.py
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
# We need these for password hashing
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///internships.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- 1. NEW: User Database Model ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# --- Enhanced Internship Model (no changes needed) ---
class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    company = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(50), nullable=False)
    sector = db.Column(db.String(50), nullable=False)
    required_skills = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500))
    duration_weeks = db.Column(db.Integer, nullable=False)
    internship_type = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return { 'id': self.id, 'title': self.title, 'company': self.company, 'location': self.location, 'sector': self.sector, 'required_skills': self.required_skills.split(','), 'description': self.description, 'duration_weeks': self.duration_weeks, 'internship_type': self.internship_type }

# --- 2. EXPANDED Dummy Data Loader ---
def add_dummy_data():
    with app.app_context():
        db.drop_all()
        db.create_all()
        internships = [
            # IT
            Internship(title='Frontend Developer Intern', company='TechSolutions', location='Bangalore', sector='IT', required_skills='React,JavaScript,HTML,CSS', description='Work on our flagship product.', duration_weeks=12, internship_type='In-Person'),
            Internship(title='Backend Developer Intern', company='DataCorp', location='Pune', sector='IT', required_skills='Python,Flask,SQL', description='Help build our new API.', duration_weeks=8, internship_type='Hybrid'),
            Internship(title='Cloud Engineering Intern', company='InfraCloud', location='Remote', sector='IT', required_skills='AWS,Docker,Kubernetes', description='Manage and scale our cloud infrastructure.', duration_weeks=16, internship_type='Remote'),
            Internship(title='Mobile App Developer', company='MobileFirst', location='Hyderabad', sector='IT', required_skills='Flutter,Dart,Firebase', description='Develop features for our popular mobile app.', duration_weeks=10, internship_type='Hybrid'),
            
            # Marketing
            Internship(title='Digital Marketing Intern', company='MarketMinds', location='Mumbai', sector='Marketing', required_skills='SEO,Social Media,Content Writing', description='Join our vibrant marketing team.', duration_weeks=10, internship_type='In-Person'),
            Internship(title='Content Creator Intern', company='CreativeContent', location='Remote', sector='Marketing', required_skills='Video Editing,Canva,Copywriting', description='Create engaging content for our social channels.', duration_weeks=8, internship_type='Remote'),
            Internship(title='Brand Strategy Intern', company='BrandUp', location='Delhi', sector='Marketing', required_skills='Market Research,PowerPoint', description='Assist in developing brand strategies for clients.', duration_weeks=12, internship_type='In-Person'),

            # Data Science
            Internship(title='Data Science Intern', company='AnalyticsHub', location='Bangalore', sector='Data Science', required_skills='Python,Pandas,ML', description='Analyse real-world datasets.', duration_weeks=12, internship_type='Remote'),
            Internship(title='Business Intelligence Intern', company='Insight BI', location='Chennai', sector='Data Science', required_skills='SQL,Tableau,Excel', description='Create dashboards and reports for business stakeholders.', duration_weeks=10, internship_type='Hybrid'),

            # Design
            Internship(title='UI/UX Design Intern', company='CreativeDesigns', location='Remote', sector='Design', required_skills='Figma,UI,UX', description='Design intuitive user interfaces.', duration_weeks=8, internship_type='Remote'),
            Internship(title='Graphic Design Intern', company='Visuals Co.', location='Kolkata', sector='Design', required_skills='Illustrator,Photoshop', description='Design marketing materials and social media graphics.', duration_weeks=6, internship_type='Hybrid'),
        ]
        db.session.bulk_save_objects(internships)
        db.session.commit()
        print("Database re-seeded with a LOT more dummy data!")

# --- 3. NEW: Authentication Endpoints ---
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data['username']
    password = data['password']
    
    if User.query.filter_by(username=username).first():
        return jsonify({'message': 'Username already exists'}), 409

    new_user = User(username=username)
    new_user.set_password(password)
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data['username']
    password = data['password']
    
    user = User.query.filter_by(username=username).first()
    
    if user is None or not user.check_password(password):
        return jsonify({'message': 'Invalid username or password'}), 401
    
    # In a real app, you'd return a JWT token here. For simplicity, we'll return a success message.
    return jsonify({'message': 'Login successful', 'username': user.username}), 200

# --- Matching Logic and Endpoint (no changes needed) ---
def find_recommendations(candidate):
    all_internships = Internship.query.all()
    recommendations = []
    MAX_SCORE = 30
    for intern in all_internships:
        score = 0
        reasons = []
        candidate_skills = set(s.strip().lower() for s in candidate['skills'])
        internship_skills = set(s.strip().lower() for s in intern.required_skills.split(','))
        common_skills_count = len(candidate_skills.intersection(internship_skills))
        if common_skills_count > 0:
            score += common_skills_count * 3
            reasons.append(f"{common_skills_count} Skill(s) Matched")
        if candidate['sector'].lower() == intern.sector.lower():
            score += 5
            reasons.append("Sector of Interest")
        if candidate['internship_type'].lower() == intern.internship_type.lower():
            score += 4
            reasons.append(f"{intern.internship_type} Preference")
        if candidate['location'].lower() == intern.location.lower():
            score += 2
            reasons.append("Preferred Location")
        elif intern.location.lower() == 'remote':
            score += 1
        if int(candidate.get('work_experience_months', 0)) > 0:
            score += 2
            reasons.append("Work Experience Valued")
        if score > 0:
            match_percentage = min(round((score / MAX_SCORE) * 100), 100)
            recommendations.append({'internship': intern.to_dict(), 'match_score': match_percentage, 'reasons': reasons})
    sorted_recs = sorted(recommendations, key=lambda x: x['match_score'], reverse=True)
    return sorted_recs[:5] # Return top 5 now

@app.route('/recommend', methods=['POST'])
def recommend():
    candidate_profile = request.json
    return jsonify(find_recommendations(candidate_profile))

if __name__ == '__main__':
    add_dummy_data()
    app.run(debug=True, port=5001)