from rich.console import Console
from engine import Question,Match,ROUNDS,TIME_LIMIT,RoundResult
import time


questions = [
    Question("The best CMS in the world?", ["A:wordPress", "B: joomla", "C: Drupal","D: Squarespace"],"A"),
Question("what is the most popular CMS?",["A: wordpress","B: joomla","C: Drupal","D: Squarespa"],"A"),
Question("What CMS is known for its user-friendly interface?",["A: Wordpress","B: Joomla","C: Drupal","D: Squarespa"],"D")
]

console=Console()
def hand_over(player):
    """to prepare the console for the next player"""
    console.clear()
    console.print(f"{player} Your turn")
    input("Are you ready?")

def ask(player,question,round):
    console.clear()
    console.print(f"round {round} of {ROUNDS}")
    console.print(f"Your turn: {player} - You have {TIME_LIMIT} seconds to answer!")
    console.print(f"{question.text}")
    for letter, option in zip("ABCD", question.options):
        console.print(f"   {letter} {option}")


    start: float = time.time()
    choice: str = input("Your answer (A-D): ")
    elapsed: float = time.time() - start

    return choice, elapsed


def show_round_result(match: Match, result: dict[str, RoundResult], question):
    console.clear()
    console.print(f"RoundResult {match.round}")
    console.print(f"Correct answer {question.correct} - {question.correct_text()}")  

    for player in match.players:
        result: RoundResult = results[player]
        choice, elapsed = match.answer_of(player)

        console.print(
            f" {player}: {choice.strip().upper()}  {result.status} "
            f"({elapsed:.1f} second) {result.points}"
        )

    

name1: str = input("نام بازیکن اول").strip()
name2: str = input("نام بازیکن دوم").strip()

match = Match(name1, name2, questions)

while not match.is_over():
    question: Question = match.start_round()

    for index, player in enumerate(match.players):
        if index == 1:
            hand_over(player)
        choice, elapsed  = ask(player, question, match.round)
        match.submit(player, choice, elapsed)

    results: dict[str, RoundResult] = match.resolve_round()
    show_round_result(match, results, question)

show_final(match)