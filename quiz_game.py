"""
Quiz Game
---------
A command-line quiz application that:
1. Loads questions from a JSON file (acts as the data store).
2. Lets the user pick a topic and answer multiple-choice questions.
3. Tracks the user's score in real time.
4. Saves score history to a local JSON file (scores.json) so progress
   can be reviewed across sessions.

Author: Saikiran Ravula
Project: UpSkill Campus Internship - Python CLI Tool
"""

import json
import os
import random
from datetime import datetime

QUESTIONS_FILE = "questions.json"
SCORES_FILE = "scores.json"


def load_questions():
    """Read the question bank from the JSON data store."""
    if not os.path.exists(QUESTIONS_FILE):
        print(f"Error: '{QUESTIONS_FILE}' not found.")
        return {}
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_scores():
    """Read past score history, if any."""
    if not os.path.exists(SCORES_FILE):
        return []
    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_score(player, topic, score, total):
    """Persist a completed quiz attempt to the score history file."""
    history = load_scores()
    history.append({
        "player": player,
        "topic": topic,
        "score": score,
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def choose_topic(topics):
    """Display available topics and let the user pick one."""
    print("\nAvailable Topics:")
    for i, topic in enumerate(topics, start=1):
        print(f"  {i}. {topic}")

    while True:
        choice = input("\nSelect a topic (enter number): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(topics):
            return topics[int(choice) - 1]
        print("Invalid choice. Please enter a valid topic number.")


def ask_question(q_num, question_data):
    """Display a single question with options and return True/False for correct answer."""
    print(f"\nQ{q_num}. {question_data['question']}")
    options = question_data["options"]
    for i, opt in enumerate(options, start=1):
        print(f"  {i}. {opt}")

    while True:
        choice = input("Your answer (enter number): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            selected = options[int(choice) - 1]
            break
        print("Invalid input. Please enter a valid option number.")

    is_correct = selected == question_data["answer"]
    if is_correct:
        print("Correct!")
    else:
        print(f"Wrong! The correct answer was: {question_data['answer']}")
    return is_correct


def run_quiz(player, questions_by_topic):
    """Main quiz flow: topic selection, questions, scoring, and summary."""
    topics = list(questions_by_topic.keys())
    topic = choose_topic(topics)
    questions = questions_by_topic[topic]
    random.shuffle(questions)

    score = 0
    total = len(questions)

    print(f"\nStarting quiz on '{topic}' — {total} questions.\n" + "-" * 40)

    for i, q in enumerate(questions, start=1):
        if ask_question(i, q):
            score += 1

    print("\n" + "=" * 40)
    print(f"Quiz complete, {player}!")
    print(f"Your score: {score}/{total} ({(score/total)*100:.1f}%)")
    print("=" * 40)

    save_score(player, topic, score, total)
    return score, total


def show_history():
    """Display past quiz attempts."""
    history = load_scores()
    if not history:
        print("\nNo quiz history yet.")
        return
    print("\nQuiz History:")
    print("-" * 60)
    for entry in history:
        pct = (entry["score"] / entry["total"]) * 100
        print(f"{entry['date']} | {entry['player']:<12} | {entry['topic']:<18} "
              f"| {entry['score']}/{entry['total']} ({pct:.1f}%)")


def main():
    print("=" * 40)
    print("   WELCOME TO THE PYTHON QUIZ GAME")
    print("=" * 40)

    questions_by_topic = load_questions()
    if not questions_by_topic:
        return

    player = input("Enter your name: ").strip() or "Player"

    while True:
        print("\n1. Take a Quiz")
        print("2. View Score History")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_quiz(player, questions_by_topic)
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("Thanks for playing. Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()