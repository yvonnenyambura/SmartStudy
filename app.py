from flask import Flask, render_template, request, redirect, flash, session
from models import create_tables, get_user, add_user, get_subjects, add_subject

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# Initialize database tables
create_tables()

# ---------------- Routes ----------------

@app.route('/')
@app.route('/landing')
def landing():
    return render_template('landing.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if not username or not password:
            flash("Please fill out all fields.", "error")
            return redirect('/signup')

        if get_user(username):
            flash("User already exists. Please log in.", "error")
            return redirect('/login')

        add_user(username, password)
        flash("Signup successful! Please log in.", "success")
        return redirect('/login')

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if get_user(username, password):
            session['user'] = username
            flash(f"Welcome, {username}!", "success")
            return redirect('/home')
        else:
            flash("Invalid credentials. Try again.", "error")
            return redirect('/login')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/landing')

@app.route('/home')
def home():
    if 'user' not in session:
        flash("Please log in to access Home.", "error")
        return redirect('/landing')

    subjects = get_subjects()
    next_topic = next((s for s in subjects if not s['completed']), None)
    total_subjects = len(subjects)
    completed_subjects = sum(1 for s in subjects if s['completed'])
    completed_percentage = (completed_subjects / total_subjects * 100) if total_subjects else 0

    return render_template('home.html',
                           next_topic=next_topic,
                           total_subjects=total_subjects,
                           completed_subjects=completed_subjects,
                           completed_percentage=completed_percentage)

@app.route('/subjects', methods=['GET', 'POST'])
def subjects():
    if 'user' not in session:
        flash("Please log in to access Subjects.", "error")
        return redirect('/login')

    if request.method == 'POST':
        name = request.form.get('subject')
        if name:
            add_subject(name)
        return redirect('/subjects')

    subjects = get_subjects()
    return render_template('subjects.html', subjects=subjects)

@app.route('/schedule')
def schedule():
    if 'user' not in session:
        flash("Please log in to access Schedule.", "error")
        return redirect('/login')

    # TODO: Add schedule logic here later
    return render_template('schedule.html')

@app.route('/progress')
def progress():
    if 'user' not in session:
        flash("Please log in to access Progress.", "error")
        return redirect('/login')

    subjects = get_subjects()
    total_subjects = len(subjects)
    completed_subjects = sum(1 for s in subjects if s['completed'])
    pending_subjects = total_subjects - completed_subjects

    return render_template('progress.html',
                           subjects=subjects,
                           total_subjects=total_subjects,
                           completed_subjects=completed_subjects,
                           pending_subjects=pending_subjects)

# run app

if __name__ == '__main__':
    app.run(debug=True)
