from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import date, time
app = Flask(__name__)
CORS(app)


database_url = os.environ.get("DATABASE_URL", "postgresql+psycopg2://postgres:0706@localhost/assignment3")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

database = SQLAlchemy(app)

class USERS(database.Model):
    __tablename__ = 'users'
    user_id = database.Column(database.Integer,primary_key=True)
    email = database.Column(database.String(100), unique=True, nullable=False)
    given_name = database.Column(database.String(100), nullable=False)
    surname = database.Column(database.String(100), nullable=False)
    city = database.Column(database.String(100))
    phone_number = database.Column(database.String(15))
    profile_description = database.Column(database.Text)
    password = database.Column(database.String(100), nullable=False)
class CAREGIVER(database.Model):
    __tablename__ = 'caregiver'
    caregiver_user_id = database.Column(database.Integer, database.ForeignKey('users.user_id'), primary_key=True)
    photo = database.Column(database.String(255))
    gender = database.Column(database.String(20))
    caregiving_type = database.Column(database.String(50))
    hourly_rate = database.Column(database.Numeric(10, 2))
class MEMBER(database.Model):
    __tablename__ = 'member'
    member_user_id = database.Column(database.Integer, database.ForeignKey('users.user_id'), primary_key=True)
    house_rules = database.Column(database.Text)
    dependent_description = database.Column(database.Text)
class ADDRESS(database.Model):
    __tablename__ = 'address'
    member_user_id = database.Column(database.Integer, database.ForeignKey('member.member_user_id'), primary_key=True)
    house_member = database.Column(database.String(20))
    street = database.Column(database.String(100))
    town = database.Column(database.String(100))
class JOB(database.Model):
    __tablename__ = 'job'
    job_id = database.Column(database.Integer, primary_key=True)
    member_user_id = database.Column(database.Integer, database.ForeignKey('member.member_user_id'), nullable=False)
    required_caregiving_type = database.Column(database.String(50))
    other_requirements = database.Column(database.Text)
    date_posted = database.Column(database.Date)
class JOB_APPLICATION(database.Model):
    __tablename__ = 'job_application'
    caregiver_user_id = database.Column(database.Integer, database.ForeignKey('caregiver.caregiver_user_id'), primary_key=True)
    job_id = database.Column(database.Integer, database.ForeignKey('job.job_id'), primary_key=True)
    date_applied = database.Column(database.Date)
class APPOINTMENT(database.Model):
    __tablename__ = 'appointment'
    appointment_id = database.Column(database.Integer, primary_key=True)
    caregiver_user_id = database.Column(database.Integer, database.ForeignKey('caregiver.caregiver_user_id'), nullable=False)
    member_user_id = database.Column(database.Integer, database.ForeignKey('member.member_user_id'), nullable=False)
    appointment_date = database.Column(database.Date)
    appointment_time = database.Column(database.Time)
    work_hours = database.Column(database.Integer)
    status = database.Column(database.String(20))

@app.route('/users', methods=['GET'])
def get_users():
    users = USERS.query.all()
    return jsonify([
        {
            "user_id": u.user_id,
            "email": u.email,
            "given_name": u.given_name,
            "surname": u.surname,
            "city": u.city,
            "phone_number": u.phone_number,
            "profile_description": u.profile_description
        } for u in users
    ])
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    u = USERS(**data)
    database.session.add(u)
    database.session.commit()
    return jsonify({"message": "User created"}), 201
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    u = USERS.query.get_or_404(user_id)
    data = request.json
    for key, value in data.items():
        setattr(u, key, value)
    database.session.commit()
    return jsonify({"message": "User updated"})
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    u = USERS.query.get_or_404(user_id)
    database.session.delete(u)
    database.session.commit()
    return jsonify({"message": "User deleted"})

@app.route('/caregivers', methods=['GET'])
def get_caregivers():
    caregivers = CAREGIVER.query.all()
    return jsonify([
        {
            "caregiver_user_id": c.caregiver_user_id,
            "photo": c.photo,
            "gender": c.gender,
            "caregiving_type": c.caregiving_type,
            "hourly_rate": str(c.hourly_rate)
        } for c in caregivers
    ])
@app.route('/caregivers', methods=['POST'])
def add_caregiver():
    data = request.json
    c = CAREGIVER(**data)
    database.session.add(c)
    database.session.commit()
    return jsonify({"message": "Caregiver created"}), 201
@app.route('/caregivers/<int:cid>', methods=['PUT'])
def update_caregiver(cid):
    c = CAREGIVER.query.get_or_404(cid)
    data = request.json
    for key, value in data.items():
        setattr(c, key, value)
    database.session.commit()
    return jsonify({"message": "Caregiver updated"})
@app.route('/caregivers/<int:cid>', methods=['DELETE'])
def delete_caregiver(cid):
    c = CAREGIVER.query.get_or_404(cid)
    database.session.delete(c)
    database.session.commit()
    return jsonify({"message": "Caregiver deleted"})

@app.route('/members', methods=['GET'])
def get_members():
    members = MEMBER.query.all()
    return jsonify([
        {
            "member_user_id": m.member_user_id,
            "house_rules": m.house_rules,
            "dependent_description": m.dependent_description
        } for m in members
    ])
@app.route('/members', methods=['POST'])
def add_member():
    m = MEMBER(**request.json)
    database.session.add(m)
    database.session.commit()
    return jsonify({"message": "Member created"}), 201
@app.route('/members/<int:mid>', methods=['PUT'])
def update_member(mid):
    m = MEMBER.query.get_or_404(mid)
    data = request.json
    for key, value in data.items():
        setattr(m, key, value)
    database.session.commit()
    return jsonify({"message": "Member updated"})
@app.route('/members/<int:mid>', methods=['DELETE'])
def delete_member(mid):
    m = MEMBER.query.get_or_404(mid)
    database.session.delete(m)
    database.session.commit()
    return jsonify({"message": "Member deleted"})

@app.route('/addresses', methods=['GET'])
def get_addresses():
    addresses = ADDRESS.query.all()
    return jsonify([
        {
            "member_user_id": a.member_user_id,
            "house_member": a.house_member,
            "street": a.street,
            "town": a.town
        } for a in addresses
    ])
@app.route('/addresses', methods=['POST'])
def add_address():
    a = ADDRESS(**request.json)
    database.session.add(a)
    database.session.commit()
    return jsonify({"message": "Address created"}), 201
@app.route('/addresses/<int:mid>', methods=['PUT'])
def update_address(mid):
    a = ADDRESS.query.get_or_404(mid)
    data = request.json
    for key, value in data.items():
        setattr(a, key, value)
    database.session.commit()
    return jsonify({"message": "Address updated"})
@app.route('/addresses/<int:mid>', methods=['DELETE'])
def delete_address(mid):
    a = ADDRESS.query.get_or_404(mid)
    database.session.delete(a)
    database.session.commit()
    return jsonify({"message": "Address deleted"})

@app.route('/jobs', methods=['GET'])
def get_jobs():
    jobs = JOB.query.all()
    return jsonify([
        {
            "job_id": j.job_id,
            "member_user_id": j.member_user_id,
            "required_caregiving_type": j.required_caregiving_type,
            "other_requirements": j.other_requirements,
            "date_posted": str(j.date_posted)
        } for j in jobs
    ])
@app.route('/jobs', methods=['POST'])
def add_job():
    j = JOB(**request.json)
    database.session.add(j)
    database.session.commit()
    return jsonify({"message": "Job created"}), 201
@app.route('/jobs/<int:jid>', methods=['PUT'])
def update_job(jid):
    j = JOB.query.get_or_404(jid)
    data = request.json
    for key, value in data.items():
        setattr(j, key, value)
    database.session.commit()
    return jsonify({"message": "Job updated"})
@app.route('/jobs/<int:jid>', methods=['DELETE'])
def delete_job(jid):
    j = JOB.query.get_or_404(jid)
    database.session.delete(j)
    database.session.commit()
    return jsonify({"message": "Job deleted"})

@app.route('/applications', methods=['GET'])
def get_applications():
    ja = JOB_APPLICATION.query.all()
    return jsonify([
        {
            "caregiver_user_id": a.caregiver_user_id,
            "job_id": a.job_id,
            "date_applied": str(a.date_applied)
        } for a in ja
    ])
@app.route('/applications', methods=['POST'])
def add_application():
    a = JOB_APPLICATION(**request.json)
    database.session.add(a)
    database.session.commit()
    return jsonify({"message": "Application created"}), 201

@app.route('/applications/<int:cid>/<int:jid>', methods=['PUT'])
def update_application(cid, jid):
    a = JOB_APPLICATION.query.get_or_404((cid, jid))
    data = request.json
    for key, value in data.items():
        setattr(a, key, value)
    database.session.commit()
    return jsonify({"message": "Application updated"})
@app.route('/applications/<int:cid>/<int:jid>', methods=['DELETE'])
def delete_application(cid, jid):
    a = JOB_APPLICATION.query.get_or_404((cid, jid))
    database.session.delete(a)
    database.session.commit()
    return jsonify({"message": "Application deleted"})

@app.route('/appointments', methods=['GET'])
def get_appointments():
    ja = APPOINTMENT.query.all()
    return jsonify([
        {
            "appointment_id": a.appointment_id,
            "caregiver_user_id": a.caregiver_user_id,
            "member_user_id": a.member_user_id,
            "appointment_date": str(a.appointment_date),
            "appointment_time": str(a.appointment_time),
            "work_hours": a.work_hours,
            "status": a.status
        } for a in ja
    ])
@app.route('/appointments', methods=['POST'])
def add_appointment():
    a = APPOINTMENT(**request.json)
    database.session.add(a)
    database.session.commit()
    return jsonify({"message": "Appointment created"}), 201
@app.route('/appointments/<int:aid>', methods=['PUT'])
def update_appointment(aid):
    a = APPOINTMENT.query.get_or_404(aid)
    data = request.json
    for key, value in data.items():
        setattr(a, key, value)
    database.session.commit()
    return jsonify({"message": "Appointment updated"})
@app.route('/appointments/<int:aid>', methods=['DELETE'])
def delete_appointment(aid):
    a = APPOINTMENT.query.get_or_404(aid)
    database.session.delete(a)
    database.session.commit()
    return jsonify({"message": "Appointment deleted"})


if __name__ == '__main__':
    app.run(debug=True)