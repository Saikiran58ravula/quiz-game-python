# Quiz Game (Python CLI)

A command-line quiz application built as part of the UpSkill Campus Python Developer internship.

## Features
- Multi-topic question bank (Python, General Knowledge, Web Development) stored in `questions.json`
- Randomized question order each attempt
- Real-time answer validation with immediate feedback
- Automatic score calculation and percentage summary
- Score history saved to `scores.json` and viewable anytime, across sessions

## How it works
1. Questions and options are loaded from a JSON file, acting as a lightweight data store.
2. The user selects a topic, then answers multiple-choice questions one at a time.
3. Each answer is checked instantly against the correct answer in the data store.
4. At the end, the score and percentage are shown, and the attempt is saved to `scores.json`.
5. Users can view their full quiz history at any time from the main menu.

## Tech used
- Python 3 (standard library only: `json`, `os`, `random`, `datetime`)
- JSON as the file-based data store (no external DB required)

## How to run
```bash
python3 quiz_game.py
```

## Project structure
```
quiz_game/
├── quiz_game.py     # Main application logic
├── questions.json   # Question bank (data store)
├── scores.json       # Auto-generated score history
└── README.md
```

## Future scope
- Add a timer per question
- Add difficulty levels
- Move from JSON file storage to SQLite/MySQL
- Build a simple GUI or web front end (Flask/Django) on top of the same logic