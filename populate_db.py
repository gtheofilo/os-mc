from app import app, db, Subject

with app.app_context():
    db.create_all()

    subjects = ["Math", "Physics", "Biology", "Chemistry"]

    for s in subjects:
        db.session.add(Subject(name=s))

    db.session.commit()
    print("Database populated!")
