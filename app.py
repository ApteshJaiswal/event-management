import os
import urllib.parse
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash
# load DB config
try:
    import db_config as cfg
    DB_USER = cfg.DB_USER
    DB_PASS = cfg.DB_PASS
    DB_HOST = cfg.DB_HOST
    DB_NAME = cfg.DB_NAME
except Exception:
    DB_USER = os.environ.get('UEMS_DB_USER', 'root')
    DB_PASS = os.environ.get('UEMS_DB_PASS', '')
    DB_HOST = os.environ.get('UEMS_DB_HOST', 'localhost')
    DB_NAME = os.environ.get('UEMS_DB_NAME', 'university_event_db')

# encode password so special characters (like @) do not break the URI
pw = urllib.parse.quote_plus(DB_PASS)

# create app
app = Flask(__name__)
app.secret_key = os.environ.get('UEMS_SECRET', 'dev-secret-change-this')

# SQLAlchemy DB URI
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{DB_USER}:{pw}@{DB_HOST}/{DB_NAME}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# import models (models.py defines db = SQLAlchemy() and the classes)
from models import db, Department, Student, Venue, Coordinator, Event, Registration

# initialize DB with app
db.init_app(app)

# --- Routes --------------------------------------------------------------
@app.route('/')
def index():
    events = Event.query.order_by(Event.event_date).all()
    return render_template('index.html', events=events)

@app.route('/event/<int:event_id>')
def event_detail(event_id):
    event = Event.query.get_or_404(event_id)
    participants = [r.student for r in event.registrations]
    return render_template('event_detail.html', event=event, participants=participants)

@app.route('/register/<int:event_id>', methods=['GET', 'POST'])
def register(event_id):
    event = Event.query.get_or_404(event_id)
    if request.method == 'POST':
        name = request.form['name'].strip()
        roll = request.form['roll'].strip()
        email = request.form.get('email')
        phone = request.form.get('phone')
        dept_id = request.form.get('dept_id') or None

        # find or create student by roll_no
        student = Student.query.filter_by(roll_no=roll).first()
        if not student:
            student = Student(student_name=name, roll_no=roll, email=email, phone=phone, dept_id=dept_id)
            db.session.add(student)
            db.session.commit()

        # create registration
        reg = Registration(event_id=event.event_id, student_id=student.student_id, reg_date=date.today(), status='Confirmed')
        db.session.add(reg)
        db.session.commit()

        flash('Registration successful!', 'success')
        return redirect(url_for('event_detail', event_id=event.event_id))

    departments = Department.query.all()
    return render_template('register.html', event=event, departments=departments)

@app.route('/admin')
def admin_index():
    events = Event.query.order_by(Event.event_date).all()
    return render_template('admin/index.html', events=events)

@app.route('/admin/new_event', methods=['GET', 'POST'])
def new_event():
    if request.method == 'POST':
        name = request.form['event_name']
        etype = request.form['event_type']
        edate = request.form['event_date']
        venue_id = request.form['venue_id'] or None
        dept_id = request.form['dept_id'] or None
        coord_id = request.form['coord_id'] or None
        desc = request.form.get('description')

        event = Event(
            event_name=name,
            event_type=etype,
            event_date=edate,
            venue_id=venue_id,
            dept_id=dept_id,
            coord_id=coord_id,
            description=desc
        )
        db.session.add(event)
        db.session.commit()
        flash('Event created', 'success')
        return redirect(url_for('admin_index'))

    venues = Venue.query.all()
    depts = Department.query.all()
    coords = Coordinator.query.all()
    return render_template('admin/new_event.html', venues=venues, depts=depts, coords=coords)

@app.route('/admin/setup')
def admin_setup():
    # create tables if not exist (quick testing only)
    db.create_all(app=app)
    flash('Database tables ensured (create_all executed). For sample data, run database.sql in MySQL.', 'info')
    return redirect(url_for('admin_index'))

# run
if __name__ == '__main__':
    app.run(debug=True)
