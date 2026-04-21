from marshmallow import Schema, fields, validates, validates_schema, ValidationError, EXCLUDE


class ExerciseSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    description = fields.Str(load_default=None)
    muscle_group = fields.Str(required=True)
    equipment = fields.Str(load_default=None)

    @validates('name')
    def validate_name(self, value):
        if not value.strip():
            raise ValidationError('Name cannot be blank')

    @validates('muscle_group')
    def validate_muscle_group(self, value):
        allowed = ['chest', 'back', 'legs', 'shoulders', 'arms', 'core', 'full body']
        if value.lower() not in allowed:
            raise ValidationError(f'Must be one of: {", ".join(allowed)}')


class WorkoutSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    description = fields.Str(load_default=None)
    duration_minutes = fields.Int(required=True)
    difficulty = fields.Str(required=True)
    exercises = fields.List(fields.Nested(ExerciseSchema), dump_only=True)

    @validates('name')
    def validate_name(self, value):
        if not value.strip():
            raise ValidationError('Name cannot be blank')

    @validates('duration_minutes')
    def validate_duration(self, value):
        if value <= 0:
            raise ValidationError('Duration must be greater than 0')

    @validates('difficulty')
    def validate_difficulty(self, value):
        allowed = ['beginner', 'intermediate', 'advanced']
        if value.lower() not in allowed:
            raise ValidationError(f'Must be one of: {", ".join(allowed)}')

    @validates_schema
    def validate_together(self, data, **kwargs):
        if data.get('name') and not data.get('difficulty'):
            raise ValidationError('Difficulty is required when name is provided')


class AddExerciseSchema(Schema):
    exercise_id = fields.Int(required=True)
    sets = fields.Int(load_default=3)
    reps = fields.Int(load_default=10)
    duration_minutes = fields.Int(load_default=None)

    @validates('sets')
    def validate_sets(self, value):
        if value <= 0:
            raise ValidationError('Sets must be greater than 0')

    @validates('reps')
    def validate_reps(self, value):
        if value <= 0:
            raise ValidationError('Reps must be greater than 0')


# reusable schema instances
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
add_exercise_schema = AddExerciseSchema()