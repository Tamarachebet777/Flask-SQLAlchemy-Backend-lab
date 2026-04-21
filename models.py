from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint
from sqlalchemy.orm import validates

db = SQLAlchemy()

# links workouts and exercises together with extra info like sets and reps
workout_exercises = db.Table(
    'workout_exercises',
    db.Column('workout_id', db.Integer, db.ForeignKey('workouts.id'), primary_key=True),
    db.Column('exercise_id', db.Integer, db.ForeignKey('exercises.id'), primary_key=True),
    db.Column('sets', db.Integer, default=3),
    db.Column('reps', db.Integer, default=10),
    db.Column('duration_minutes', db.Integer, nullable=True)
)


class Workout(db.Model):
    __tablename__ = 'workouts'
    __table_args__ = (
        CheckConstraint('length(name) > 0', name='workout_name_not_empty'),
        CheckConstraint('duration_minutes > 0', name='workout_duration_positive'),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255))
    duration_minutes = db.Column(db.Integer, nullable=False)
    difficulty = db.Column(db.String(50), nullable=False)

    exercises = db.relationship('Exercise', secondary=workout_exercises, back_populates='workouts')

    @validates('name')
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError('Workout name cannot be empty')
        return value

    @validates('difficulty')
    def validate_difficulty(self, key, value):
        allowed = ['beginner', 'intermediate', 'advanced']
        if value.lower() not in allowed:
            raise ValueError(f'Difficulty must be beginner, intermediate, or advanced')
        return value.lower()

    @validates('duration_minutes')
    def validate_duration(self, key, value):
        if value <= 0:
            raise ValueError('Duration must be greater than 0')
        return value

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'duration_minutes': self.duration_minutes,
            'difficulty': self.difficulty,
            'exercises': [e.to_dict() for e in self.exercises]
        }


class Exercise(db.Model):
    __tablename__ = 'exercises'
    __table_args__ = (
        CheckConstraint('length(name) > 0', name='exercise_name_not_empty'),
        CheckConstraint("length(muscle_group) > 0", name='exercise_muscle_group_not_empty'),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(255))
    muscle_group = db.Column(db.String(100), nullable=False)
    equipment = db.Column(db.String(100))

    workouts = db.relationship('Workout', secondary=workout_exercises, back_populates='exercises')

    @validates('name')
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError('Exercise name cannot be empty')
        return value

    @validates('muscle_group')
    def validate_muscle_group(self, key, value):
        allowed = ['chest', 'back', 'legs', 'shoulders', 'arms', 'core', 'full body']
        if value.lower() not in allowed:
            raise ValueError(f'Muscle group must be one of: {", ".join(allowed)}')
        return value.lower()

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'muscle_group': self.muscle_group,
            'equipment': self.equipment
        }