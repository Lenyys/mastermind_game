# Django project games
# MASTERMIND

This web aplication is for everyone who enjoys playing the Mastermind game.

## How to play
- before starting the game you have to choose difficulty level
![mastermind1.png](static/img/mastermind1.png)
- after pressing Start Game button, the game will begin
- on game page, you will find the rules for your own game
- by clicking on the white rounded squares, color options will appear
![mastermind4.png](static/img/mastermind4.png)
- choose a color or leave the option empty if you want
- after selecting your color quesses, click on Submit guess button
- Each round will be evaluated, and you'll see how many colors are correct
![mastermind2.png](static/img/mastermind2.png)
- evaluation 
  - a black circle = correct color in the correct position
  - a white circle = correct color in the wrong position
- if you guess the correct combination in 10 or fewer attempts, you win
- otherwise you lose
![mastermind3.png](static/img/mastermind3.png)

## Installation 
1. Clone the repository
```bash
https://github.com/Lenyys/mastermind_game.git
cd mastermind_game
```
2. Create and activate a virtual environment
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Run the development server
```bash
python manage.py runserver
```
## 🔧 Technologies
- Django (backend, templates)
- Bootstrap
- Git (.gitignore)
