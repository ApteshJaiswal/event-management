from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Department(db.Model):
    __tablename__ = 'Department'
    dept_id = db.Column(db.Integer, primary_key=True)
    dept_name = db.Column(db.String(100), nullable=False)
    hod_name = db.Column(db.String(100))
    events = db.relationship('Event', backref='department', lazy=True)

class Student(db.Model):
    __tablename__ = 'Student'
    student_id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100), nullable=False)
    roll_no = db.Column(db.String(50), unique=True, nullable=False)
    dept_id = db.Column(db.Integer, db.ForeignKey('Department.dept_id'))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    registrations = db.relationship('Registration', backref='student', lazy=True)

class Venue(db.Model):
    __tablename__ = 'Venue'
    venue_id = db.Column(db.Integer, primary_key=True)
    venue_name = db.Column(db.String(100))
    capacity = db.Column(db.Integer)
    location = db.Column(db.String(100))
    events = db.relationship('Event', backref='venue', lazy=True)

class Coordinator(db.Model):
    __tablename__ = 'Coordinator'
    coord_id = db.Column(db.Integer, primary_key=True)
    coord_name = db.Column(db.String(100))
    role = db.Column(db.String(50))
    phone = db.Column(db.String(15))
    email = db.Column(db.String(100))
    events = db.relationship('Event', backref='coordinator', lazy=True)

class Event(db.Model):
    __tablename__ = 'Event'
    event_id = db.Column(db.Integer, primary_key=True)
    event_name = db.Column(db.String(150))
    event_type = db.Column(db.String(50))
    event_date = db.Column(db.Date)
    venue_id = db.Column(db.Integer, db.ForeignKey('Venue.venue_id'))
    dept_id = db.Column(db.Integer, db.ForeignKey('Department.dept_id'))
    coord_id = db.Column(db.Integer, db.ForeignKey('Coordinator.coord_id'))
    description = db.Column(db.Text)
    registrations = db.relationship('Registration', backref='event', lazy=True)

class Registration(db.Model):
    __tablename__ = 'Registration'
    reg_id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('Event.event_id'))
    student_id = db.Column(db.Integer, db.ForeignKey('Student.student_id'))
    reg_date = db.Column(db.Date)
    status = db.Column(db.String(20))
