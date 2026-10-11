import json
import os
from datetime import datetime

HIGHSCORE_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "highscores.json")
DEFAULT_SCORES = [
    {"rank": 1, "score": 250, "date": "2026-10-10"},
    {"rank": 2, "score": 180, "date": "2026-10-09"},
    {"rank": 3, "score": 120, "date": "2026-10-08"},
    {"rank": 4, "score": 80,  "date": "2026-10-07"},
    {"rank": 5, "score": 40,  "date": "2026-10-06"}
]

class HighScoreManager:
    def __init__(self, filepath=HIGHSCORE_FILE):
        self.filepath = filepath
        self.scores = self.load_scores()

    def load_scores(self):
        if not os.path.exists(self.filepath):
            self.save_scores(DEFAULT_SCORES)
            return list(DEFAULT_SCORES)
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) > 0:
                    return data[:5]
        except Exception:
            pass
        self.save_scores(DEFAULT_SCORES)
        return list(DEFAULT_SCORES)

    def save_scores(self, scores):
        try:
            with open(self.filepath, "w") as f:
                json.dump(scores[:5], f, indent=4)
        except Exception as e:
            print(f"Error saving high scores: {e}")

    def add_score(self, score):
        """Adds a score if it qualifies for top 5. Returns (is_high_score, rank)."""
        current = [item["score"] for item in self.scores]
        if len(current) < 5 or score > min(current):
            today = datetime.now().strftime("%Y-%m-%d")
            entry = {"score": int(score), "date": today}
            self.scores.append(entry)
            self.scores.sort(key=lambda x: x["score"], reverse=True)
            self.scores = self.scores[:5]
            for idx, item in enumerate(self.scores):
                item["rank"] = idx + 1
            self.save_scores(self.scores)
            rank = [i + 1 for i, item in enumerate(self.scores) if item["score"] == score and item["date"] == today]
            return True, rank[0] if rank else 1
        return False, None

    def get_top_score(self):
        return self.scores[0]["score"] if self.scores else 0
