from django import forms

from example.models import Turtle


class TurtleForm(forms.ModelForm):
    class Meta:
        model = Turtle
        fields = ["mama", "dada"]
