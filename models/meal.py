from database import db
from datetime import datetime


class Meal(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(100), nullable=False)
    include_diet = db.Column(db.Boolean, nullable=False)
    eat_at = db.Column(db.DateTime(timezone=True), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=db.func.now())
    updated_at = db.Column(db.DateTime(timezone=True), default=db.func.now(
    ), onupdate=datetime.now())

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "include_diet": self.include_diet,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
