"""Socratic hints — nudge the learner without giving away the answer."""

HINTS: dict[str, list[str]] = {
    "two-sum": [
        "What information do you need to know about a number once you've seen it?",
        "If you fix one element, what are you looking for in the rest of the array?",
        "Could a structure that maps value → index help you avoid nested loops?",
        "Walk through [2,7,11,15] with target 9: when you see 2, what complement would complete the pair?",
    ],
    "valid-parens": [
        "What does 'most recent open bracket' suggest about the order you process characters?",
        "When you see a closing bracket, what must already be on your 'pending' list?",
        "Try the string '([)]' on paper — where does the logic break?",
        "An empty stack at the end is necessary but not sufficient — when else might you fail early?",
    ],
    "merge-intervals": [
        "If intervals overlap, what single property of their endpoints tells you that?",
        "What happens to your merge logic if intervals arrive unsorted?",
        "After sorting by start time, when can you extend the current interval vs start a new one?",
        "Draw [[1,4],[4,5]] — do they overlap? How does your rule handle touching endpoints?",
    ],
    "lru-cache": [
        "You need O(1) lookup and O(1) reordering — which two structures pair well for that?",
        "On `get`, the item becomes 'most recently used'. Where does it move in your ordering?",
        "When capacity is exceeded, which item leaves — the one you haven't touched in the longest time?",
        "Sketch `put` then `get` on paper: which pointers or links change at each step?",
    ],
}


def next_hint(problem_id: str, level: int) -> dict:
    hints = HINTS.get(problem_id, [])
    if not hints:
        return {
            "level": level,
            "hint": "Break the problem into a small example and trace it by hand.",
            "exhausted": True,
        }
    idx = min(level, len(hints) - 1)
    return {
        "level": idx,
        "hint": hints[idx],
        "exhausted": idx >= len(hints) - 1,
        "remaining": max(0, len(hints) - idx - 1),
    }
