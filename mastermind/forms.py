
from django import forms

class DifficultyForm(forms.Form):
    DIFICULTY_CHOICES = [
        ('1', 'Easy - 4 colors, no repeats'),
        ('2', 'Medium - 4 colors - repeats allowed'),
        ('3', 'Hard - 6 colors - no repeats'),
        ('4', 'Extreme - 6 colors - repeats allowed')
    ]
    difficulty = forms.ChoiceField(
        label='Choose difficulty:',
        choices=DIFICULTY_CHOICES,
        widget=forms.RadioSelect,
        required=True,
        initial='1'
        )
