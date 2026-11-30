from engine import Question, ROUNDS
from pathlib import Path
import json
import random
QUESTIONS_PATH = "questions.json"
LEADERBOARD_PATH = "leaderboard.json"

class QuestionBank:
    def __init__(self, path: str = QUESTIONS_PATH) -> None:
        with open(path, encoding="utf-8") as f:
            raw = json.load(f)

        self._questions: list[Question] = []
        for item in raw:
            self._questions.append(
                Question(
                    item["text"],
                    item["options"],
                    item["correct"],
                )
            )

    def count(self) -> int:
     return len(self._questions)

    def pick(self, n: int = ROUNDS) -> list[Question]:
     if self.count() < n:
        raise ValueError(
            f"Bank Soal {self.count()} Soal Darad, Baraye Yek Mosabeghe {n}"
        )
     return random.sample(self._questions, n)

class ScoreBoard:
   def __init__(self, path: str = LEADERBOARD_PATH) -> None:
      self._path = Path(path)
      self._data: dict[str, dict[str, int]] = {}

      if self._path.exists():
         with open(self._path, encoding="utf-8") as f:
            self._data = json.load(f)

   def is_empty(self) -> bool:
      return not self._data

   def record(self, winner, player1, score1, player2, score2) -> None:
      for name, points in [(player1, score1), (player2, score2)]:
          if name not in self._data:
            self._data[name] = {"wins": 0, "points": 0}
          self._data[name]["points"] += points

      if winner is not None:
         self._data[winner]["wins"] += 1

      self._save()


        