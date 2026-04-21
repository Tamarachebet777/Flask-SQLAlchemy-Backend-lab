import os
from flask import Flask
from flask_migrate import Migrate
from models import db


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workout.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Migrate(app, db)

    from routes.workouts import workouts_bp
    from routes.exercises import exercises_bp
    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)


    return app



app = create_app()

if __name__ == '__main__':
    app.run(debug=True)