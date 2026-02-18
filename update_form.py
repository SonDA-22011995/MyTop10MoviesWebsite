from flask_wtf import FlaskForm as Form
from wtforms import IntegerField, DecimalField, TextAreaField, SubmitField, StringField
from wtforms.validators import DataRequired,NumberRange

class UpdateRatingForm(Form):
    # ranking = IntegerField(
    #     'Your ranking',
    #     validators=[DataRequired(), NumberRange(max=100)]
    # )
    rating = DecimalField(
        'Your rating out of 10 e.g 7.5',
        places=1,
        validators=[DataRequired(), NumberRange(max =10)]
    )
    review = TextAreaField('Your review', validators=[DataRequired()])
    button = SubmitField('Done')

class UpdateTitleForm(Form):
    title = StringField('Movie title', validators=[DataRequired()])
    button = SubmitField('Add movie')