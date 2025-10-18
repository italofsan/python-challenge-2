from database import db

class Meal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(1000), nullable=False)
    created_at = db.Column(db.String(20), nullable=False)
    is_within_diet = db.Column(db.Boolean, nullable=False, default=False)