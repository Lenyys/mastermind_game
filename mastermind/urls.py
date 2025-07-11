
from django.urls import path

from mastermind.views import choose_difficulty, play_logic

urlpatterns = [
    path("choose_difficulty/", choose_difficulty, name='choose_difficulty'),
    path("play/", play_logic, name='play_logic'),

]
