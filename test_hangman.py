"""python test_hangman.py - PS 55 ke 4 test cases"""
import io, contextlib
from hangman import play_game

def run(secret, guesses):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = play_game(secret_word=secret, guesses=guesses)
    return result, buf.getvalue()

def check(name, cond, out):
    print(f"{name}: {'PASS' if cond else 'FAIL'}")
    if not cond: print(out)
    return cond

all_pass = True
# Test 1
r, out = run("python", ["p","y","t","h","o","n"])
all_pass &= check("Test 1 Normal", r==True and "Progress: p _ _ _ _ _" in out and "Progress: p y t h o n" in out and "You won! The word was python." in out and "Wrong guesses: 0/6" in out, out)
# Test 2
r, out = run("python", ["a","b","c","d","e","f"])
all_pass &= check("Test 2 Boundary", r==False and "Wrong (6/6)" in out and "Game Over! The word was python." in out, out)
# Test 3
r, out = run("python", ["1","ab","p","p","y","t","h","o","n"])
all_pass &= check("Test 3 Invalid", out.count("Invalid input. Enter a single letter.")==2 and "You already guessed 'p'. Try another letter." in out and "p: Correct" in out and r==True, out)
# Test 4
r, out = run("python", ["p","z","y","x","t","h","o","n"])
all_pass &= check("Test 4 Valid Mix", r==True and "p: Correct" in out and "z: Wrong (1/6)" in out and "y: Correct" in out and "x: Wrong (2/6)" in out and "You won! The word was python." in out and "Wrong guesses: 2/6" in out, out)
print("ALL 4 CASES PASS" if all_pass else "SOME FAILED")
