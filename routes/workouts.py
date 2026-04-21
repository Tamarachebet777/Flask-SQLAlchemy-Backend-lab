from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from models import db, Workout, Exercise, workout_exercises
from schemas import workout_schema, workouts_schema, add_exercise_schema

workouts_bp = Blueprint('workouts', __name__)


@workouts_bp.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(workouts_schema.dump(workouts)), 200


@workouts_bp.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return jsonify({'error': 'Workout not found'}), 404
    return jsonify(workout_schema.dump(workout)), 200


@workouts_bp.route('/workouts', methods=['POST'])
def create_workout():
    try:
        data = workout_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400

    try:
        workout = Workout(**data)
        db.session.add(workout)
        db.session.commit()
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    return jsonify(workout_schema.dump(workout)), 201


@workouts_bp.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return jsonify({'error': 'Workout not found'}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({'message': f'{workout.name} deleted'}), 200


# add an exercise to a workout
@workouts_bp.route('/workouts/<int:id>/exercises', methods=['POST'])
def add_exercise(id):
    workout = Workout.query.get(id)
    if not workout:
        return jsonify({'error': 'Workout not found'}), 404

    try:
        data = add_exercise_schema.load(request.get_json())
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400

    exercise = Exercise.query.get(data['exercise_id'])
    if not exercise:
        return jsonify({'error': 'Exercise not found'}), 404

    if exercise in workout.exercises:
        return jsonify({'error': 'Exercise already in this workout'}), 409

    db.session.execute(workout_exercises.insert().values(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data.get('sets', 3),
        reps=data.get('reps', 10),
        duration_minutes=data.get('duration_minutes')
    ))
    db.session.commit()

    return jsonify(workout_schema.dump(workout)), 201