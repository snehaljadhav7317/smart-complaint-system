from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
# Uses a local SQLite file - no complex database setup required
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///complaints.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
app.secret_key = 'super_secret_college_key' # Required by Flask to manage user sessions safely

# Hardcoded credentials for the college admin
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'password123'
# --- DATABASE MODEL ---
class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), default='General')
    status = db.Column(db.String(20), default='Open')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# --- SMART LOGIC: AUTO-ROUTING ---
def auto_route_category(description):
    """Scans the complaint text to automatically assign a department."""
    text = description.lower()
    if any(word in text for word in ['wifi', 'internet', 'network', 'computer']):
        return 'IT Support'
    elif any(word in text for word in ['water', 'cleaning', 'desk', 'restroom']):
        return 'Facility Management'
    elif any(word in text for word in ['course', 'exam', 'professor', 'grade']):
        return 'Academic'
    return 'General'

# --- ROUTES ---
@app.route('/')
def index():
    # Displays the submission form
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    title = request.form.get('title')
    description = request.form.get('description')
    
    # Apply the smart routing logic before saving
    category = auto_route_category(description)
    
    # Save to database
    new_complaint = Complaint(title=title, description=description, category=category)
    db.session.add(new_complaint)
    db.session.commit()
    
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check if the credentials match
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('dashboard'))
        else:
            return "Invalid username or password. Please try again."
            
    # If it's a GET request, just show the login page
    return render_template('login.html')

@app.route('/logout')
def logout():
    # Remove the user from the session
    session.pop('logged_in', None)
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    # SECURITY CHECK: If not logged in, kick them back to the login screen
    if not session.get('logged_in'):
        return redirect(url_for('login'))
        
    complaints = Complaint.query.order_by(Complaint.timestamp.desc()).all()
    return render_template('dashboard.html', complaints=complaints)

@app.route('/resolve/<int:id>', methods=['POST'])
def resolve(id):
    # Fetch the specific complaint from the database
    complaint = Complaint.query.get_or_404(id)
    
    # Update the status
    complaint.status = 'Resolved'
    db.session.commit()
    
    # Refresh the dashboard
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    # Automatically creates the database file if it doesn't exist
    with app.app_context():
        db.create_all()
    app.run(debug=True)