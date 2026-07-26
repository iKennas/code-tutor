"""In-memory progress tracking per user."""

from dataclasses import dataclass, field


@dataclass
class ProblemProgress:
    solved: bool = False
    hints_used: int = 0
    attempts: int = 0


@dataclass
class UserProgress:
    problems: dict[str, ProblemProgress] = field(default_factory=dict)


class ProgressStore:
    def __init__(self):
        self._users: dict[str, UserProgress] = {}

    def _user(self, user_id: str) -> UserProgress:
        if user_id not in self._users:
            self._users[user_id] = UserProgress()
        return self._users[user_id]

    def get(self, user_id: str) -> dict:
        u = self._user(user_id)
        solved = [pid for pid, p in u.problems.items() if p.solved]
        return {
            "user_id": user_id,
            "solved": solved,
            "solved_count": len(solved),
            "details": {
                pid: {
                    "solved": p.solved,
                    "hints_used": p.hints_used,
                    "attempts": p.attempts,
                }
                for pid, p in u.problems.items()
            },
        }

    def record_attempt(self, user_id: str, problem_id: str) -> dict:
        u = self._user(user_id)
        prog = u.problems.setdefault(problem_id, ProblemProgress())
        prog.attempts += 1
        return self.get(user_id)

    def record_hint(self, user_id: str, problem_id: str) -> dict:
        u = self._user(user_id)
        prog = u.problems.setdefault(problem_id, ProblemProgress())
        prog.hints_used += 1
        return self.get(user_id)

    def mark_solved(self, user_id: str, problem_id: str) -> dict:
        u = self._user(user_id)
        prog = u.problems.setdefault(problem_id, ProblemProgress())
        prog.solved = True
        return self.get(user_id)
