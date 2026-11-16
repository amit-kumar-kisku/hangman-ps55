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
- 🧪 Test mode — includes all 4 test cases for PS 55

---

## 📁 Project Structure

```
hangman_ps55/
├── hangman.py        # Main game + visual (HANGMAN_STAGES)
├── test_hangman.py  # 4 test cases as per PS 55
└── README.md         # This file
```

---

## ▶️ How to Run

### 1. To Play the Game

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
Guess a letter: p
p: Correct
Progress: p _ _ _ _ _
```

### 2. To Run the Tests

```bash
python test_hangman.py
```

Expected output:

```
Test 1 Normal: PASS
Test 2 Boundary: PASS
Test 3 Invalid: PASS
Test 4 Valid Mix: PASS
ALL 4 CASES PASS
```

> **Note:** In test mode, the Hangman visual is kept OFF so that the output matches the PS 55 Expected Output exactly.
> While playing the game, the visual is ON.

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

## 🧪 Test Cases (PS 55)

| Test | What it checks |
| :--- | :--- |
| **Test 1 — Normal** | Winning with correct guesses |
| **Test 2 — Boundary** | Game Over after 6 wrong guesses |
| **Test 3 — Invalid** | Numbers, symbols and empty input |
| **Test 4 — Valid Mix** | Mix of correct, wrong and repeated guesses |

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
