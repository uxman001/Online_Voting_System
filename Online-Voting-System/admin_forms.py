from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, DateTimeLocalField
from wtforms.validators import DataRequired, Optional

class PollForm(FlaskForm):
    title = StringField("Poll Title", validators=[DataRequired()])

    description = TextAreaField("Description")

    start_time = DateTimeLocalField(
        "Start Time",
        format="%Y-%m-%dT%H:%M",
        validators=[Optional()]
    )

    end_time = DateTimeLocalField(
        "End Time",
        format="%Y-%m-%dT%H:%M",
        validators=[Optional()]
    )

    submit = SubmitField("Save Poll")


class OptionForm(FlaskForm):

    option_text = StringField(
        "Option",
        validators=[DataRequired()]
    )

    submit = SubmitField("Add Option")