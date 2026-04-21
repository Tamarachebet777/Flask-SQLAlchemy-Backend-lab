Flask-SQLAlchemy-Backend-lab

Description
 A workout tracking application used by personal trainers. The API will be responsible for tracking workouts and their associated exercises.

Instructions
1. Create a Github repository
2. Clone the repository to your local machine
3. Run the following commands:
      python -m venv venv
      source venv/Scripts/activate
      pip install flask
      pip install flask-migrate
      pip install flask-sqlalchemy
      pip install marshmallow
      flask db init
      flask db migrate -m "initial migration"
      flask db upgrade
      python seed.py

4. Set flask entry point by running 
5. Flask run to run the server

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | /workouts | Get all workouts |
| GET | /workouts/<id> | Get one workout |
| POST | /workouts | Create a workout |
| DELETE | /workouts/<id> | Delete a workout |
| POST | /workouts/<id>/exercises | Add exercise to workout |
| GET | /exercises | Get all exercises |
| GET | /exercises/<id> | Get one exercise |
| POST | /exercises | Create an exercise |
| DELETE | /exercises/<id> | Delete an exercise |

 Validations
Table constraints — name not empty, duration positive, muscle group not empty

Model validations — difficulty must be beginner/intermediate/advanced,
duration > 0, name not blank

Schema validations — required fields enforced, sets/reps > 0,
muscle group must be valid value