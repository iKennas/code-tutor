"""Curated LeetCode-style practice problems."""

PROBLEMS = [
    {
        "id": "two-sum",
        "title": "Two Sum",
        "difficulty": "easy",
        "tags": ["array", "hash-map"],
        "description": (
            "Given an array of integers `nums` and an integer `target`, return "
            "indices of the two numbers that add up to `target`. "
            "You may assume each input has exactly one solution."
        ),
        "examples": [
            {"input": "nums = [2,7,11,15], target = 9", "output": "[0,1]"},
            {"input": "nums = [3,2,4], target = 6", "output": "[1,2]"},
        ],
        "starter_code": "def two_sum(nums, target):\n    pass\n",
    },
    {
        "id": "valid-parens",
        "title": "Valid Parentheses",
        "difficulty": "easy",
        "tags": ["stack", "string"],
        "description": (
            "Given a string `s` containing just `(`, `)`, `{`, `}`, `[` and `]`, "
            "determine if the input string is valid. Open brackets must be closed "
            "by the same type in the correct order."
        ),
        "examples": [
            {"input": 's = "()"', "output": "true"},
            {"input": 's = "(]"', "output": "false"},
        ],
        "starter_code": "def is_valid(s):\n    pass\n",
    },
    {
        "id": "merge-intervals",
        "title": "Merge Intervals",
        "difficulty": "medium",
        "tags": ["array", "sorting"],
        "description": (
            "Given an array of intervals where `intervals[i] = [start, end]`, "
            "merge all overlapping intervals and return the result."
        ),
        "examples": [
            {"input": "[[1,3],[2,6],[8,10],[15,18]]", "output": "[[1,6],[8,10],[15,18]]"},
        ],
        "starter_code": "def merge(intervals):\n    pass\n",
    },
    {
        "id": "lru-cache",
        "title": "LRU Cache",
        "difficulty": "medium",
        "tags": ["design", "hash-map"],
        "description": (
            "Design a data structure that follows the constraints of a "
            "Least Recently Used (LRU) cache. Implement `get` and `put` "
            "in O(1) average time."
        ),
        "examples": [
            {"input": "capacity=2; put(1,1); put(2,2); get(1); put(3,3)", "output": "1 then evict key 2"},
        ],
        "starter_code": "class LRUCache:\n    def __init__(self, capacity):\n        pass\n",
    },
]


def list_problems():
    return [
        {
            "id": p["id"],
            "title": p["title"],
            "difficulty": p["difficulty"],
            "tags": p["tags"],
        }
        for p in PROBLEMS
    ]


def get_problem(problem_id: str) -> dict | None:
    for p in PROBLEMS:
        if p["id"] == problem_id:
            return p
    return None
