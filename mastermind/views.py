from django.shortcuts import render, redirect

from mastermind.forms import DifficultyForm
from mastermind.mastermind_python.gameLogicConfig import GameLogicConfig
from mastermind.mastermind_python.logicGame import LogicGame


# Create your views here.
def home(request):
    return render(request, 'home.html')


def choose_difficulty(request):
    request.session.flush()
    if request.method == 'POST':
        form = DifficultyForm(request.POST)
        if form.is_valid():
            difficulty = form.cleaned_data['difficulty']
            request.session['difficulty'] = difficulty
            return redirect('play_logic')
    else:
        form = DifficultyForm()
    return render(request, 'mastermind/choose_difficulty.html', {'form': form})

def play_logic(request):
    difficulty = request.session.get('difficulty')
    if not difficulty:
        return redirect('choose_difficulty')

    config = GameLogicConfig(difficulty)
    game = LogicGame(config)

    if 'corect_combination' not in request.session:
        request.session['corect_combination'] = game.corect_combination

    game.corect_combination = request.session['corect_combination']
    guesses = request.session.get('guesses', [])
    evaluations = request.session.get('evaluations', [])
    won = request.session.get('won', False)

    if request.method == 'POST':
        guess = []
        for i in range(game.colors_length):
            color = request.POST.get(f'color{i}')
            if color:
                guess.append(color)
            else:
                guess.append("")
        black, white = game.evaluate_guess(guess)
        guesses.append(guess)
        evaluations.append({'black': black, 'white': white, 'wrong': game.colors_length - (black + white)})

        request.session['guesses'] = guesses
        request.session['evaluations'] = evaluations
        if black == game.colors_length:
            won = True
        request.session['won'] = won
        return redirect('play_logic')

    guess_results = list(zip(guesses, evaluations))
    color_options = list(zip(game.colors, ["🔴", "🟢", "🔵", "🟡", "🟣", "🟠"]))

    corect_combination_colors = []
    for color in game.corect_combination:
        for tuple in color_options:
            if tuple[0] == color:
                corect_combination_colors.append(tuple[1])


    return render(request, 'mastermind/play_logic.html', {
        'max_tries': game.max_tries,
        'col_width': 3 if game.colors_length == 4 else 2 if game.colors_length == 6 else None,
        # 'colors': game.colors,
        'color_length': game.colors_length,
        # 'number_of_tries': len(guesses),
        'allow_duplicates': game.allow_duplicates,
        'guess_results': guess_results,
        'color_options': color_options,
        'won': won,
        "game_over": len(guesses) >= game.max_tries,
        "corect_combination": corect_combination_colors,
        "container_width": 400 if game.colors_length == 4 else 600,

    })
