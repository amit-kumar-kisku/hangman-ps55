# 🎮 Hangman Game — PS 55

A classic Hangman word-guessing game built in Python.
Guess the hidden word letter by letter before the hangman is fully drawn — you get **6 wrong guesses**.

This project is built exactly as per the **PS 55 Expected Output**.

---

## ✨ Features

- 🎲 Random word from a list of 15 words (`python`, `banana`, `castle`, `planet`, ...)
- 🧍 ASCII Hangman visual — the figure is drawn step by step on every wrong guess
- ✅ Input validation — only 1 letter is allowed; numbers, symbols and empty input are rejected
- 🔁 Repeat guess detection — `You already guessed 'p'...`
- 🏆 Win / Lose message + `Wrong guesses: x/6`
- 🔄 Play Again option — `Play again? (y/n)`
- ⭐ Current Score + Highest Score — shown side by side on every turn
- 💾 Highest Score saved in a file — `highscore.txt`, so it stays saved even after closing the game

---

## 📁 Project Structure

```
hangman_ps55/
├── hangman.py        # Main game + visual (HANGMAN_STAGES)
├── highscore.txt     # Highest Score (auto-created on first run)
└── README.md         # This file
```

---

## ▶️ How to Run

### To Play the Game

```bash
python hangman.py
```

Example:

```
  +---+
  |   |
      |
      |
      |
      |
=========

Progress: _ _ _ _ _ _
Score: 0 | Highest Score: 0
Guess a letter: p
p: Correct
Progress: p _ _ _ _ _
Score: 0 | Highest Score: 0
```

---

## 🕹️ Game Rules

| Item | Detail |
| :--- | :--- |
| Total wrong guesses | **6** |
| Win | Guess the complete word |
| Lose | Make 6 wrong guesses |
| Valid input | Only 1 English letter (`a` - `z`) |
| Invalid input | `Invalid input. Enter a single letter.` |

---

## ⭐ Scoring System

Score is given only on winning a game.

| Item | Detail |
| :--- | :--- |
| Formula | `(6 - wrong) * 10` |
| Win with 0 wrong | `60 points` |
| Win with 2 wrong | `40 points` |
| Lose | `0 points` |
| Current Score | Adds up in the same session, e.g. 1st win 60 + 2nd win 40 = 100 |
| Highest Score | Biggest Current Score ever, shown next to Current Score |

Example:

```
You won! The word was python.
You earned: 60 points
Score: 60 | Highest Score: 60
```

### 💾 How Highest Score is Saved

- Highest Score is stored in `highscore.txt`
- The file is created automatically on first run
- Inside the file there is only one number, e.g. `120`
- On next run, the game loads that number and shows it as Highest Score
- If you delete `highscore.txt`, Highest Score starts again from `0`
- Current Score always starts from `0` on every new run

---

## 🧍 Hangman Stages

```
wrong = 0          wrong = 3          wrong = 6
  +---+              +---+              +---+
  |   |              |   |              |   |
      |              O   |              O   |
      |             /|   |             /|\  |
      |                  |             / \  |
      |                  |                  |
=========            =========            =========
```

---

## 🛠️ Requirements

- Python 3.x
- No extra libraries required — only `random` (built-in)

---

## 👨‍💻 Author

**PS 55 — Hangman Game**

---

## 📜 License

This project is built for learning and college submission. Free to use for education.
