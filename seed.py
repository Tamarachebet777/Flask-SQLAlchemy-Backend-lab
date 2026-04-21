from app import app
from models import db, Workout, Exercise, workout_exercises

with app.app_context():
    # creates all tables directly without migrations
    db.create_all()

    squat = Exercise(name='Barbell Squat', muscle_group='legs',
                     description='A compound lower body movement', equipment='Barbell')
    bench = Exercise(name='Bench Press', muscle_group='chest',
                     description='A compound chest movement', equipment='Barbell')
    deadlift = Exercise(name='Deadlift', muscle_group='back',
                        description='A full body pull movement', equipment='Barbell')
    plank = Exercise(name='Plank', muscle_group='core',
                     description='Isometric core hold', equipment=None)
    curl = Exercise(name='Bicep Curl', muscle_group='arms',
                    description='Isolation arm exercise', equipment='Dumbbells')

    db.session.add_all([squat, bench, deadlift, plank, curl])
    db.session.commit()

    leg_day = Workout(name='Leg Day', difficulty='intermediate',
                      duration_minutes=60, description='Heavy lower body session')
    push_day = Workout(name='Push Day', difficulty='advanced',
                       duration_minutes=75, description='Chest and shoulders')
    core_blast = Workout(name='Core Blast', difficulty='beginner',
                         duration_minutes=30, description='Core focused workout')

    db.session.add_all([leg_day, push_day, core_blast])
    db.session.commit()

    db.session.execute(workout_exercises.insert().values(
        workout_id=leg_day.id, exercise_id=squat.id, sets=4, reps=8))
    db.session.execute(workout_exercises.insert().values(
        workout_id=leg_day.id, exercise_id=deadlift.id, sets=3, reps=5))
    db.session.execute(workout_exercises.insert().values(
        workout_id=push_day.id, exercise_id=bench.id, sets=4, reps=6))
    db.session.execute(workout_exercises.insert().values(
        workout_id=core_blast.id, exercise_id=plank.id, sets=3, reps=1, duration_minutes=1))
    db.session.execute(workout_exercises.insert().values(
        workout_id=push_day.id, exercise_id=curl.id, sets=3, reps=12))

    db.session.commit()
    print("Done — seeded workouts and exercises")