# The prompt is the whole job

## The deal

> **Vibe coding is not a replacement for thinking and learning.**
>
> **It extends what you can do beyond what you could do on your own.**
>
> **But you must be able to judge how well it did.**

You are not typing the game today. You are **specifying** it. Then you make
Cline explain what it wrote, and you check whether the explanation is true.

**The standing rule:** if you cannot say what a line does, you do not keep it.

## Cline does exactly what you said

And nothing you forgot to say. It will not tell you what it had to guess.

That is the entire difficulty. A prompt is not a wish — it is a
specification, and a specification is something somebody else could follow
without asking you a single question.

## A prompt has parts, like a program

| Part | What it answers | Example |
|---|---|---|
| **WHAT** | the kind of program, and the toolkit | a GUI in Python, using tkinter |
| **THE PARTS** | every piece you want to **see**, with numbers | one window, nine buttons in a 3x3 grid, a label under it |
| **THE BEHAVIOUR** | what happens when somebody does something | clicking a blank square puts X, then O |
| **THE SHAPE** | how you want the code organised | the five parts, with the banner comments |
| **THE LIMITS** | what it must not use or do | standard library only, no classes, plain if/else |
| **WHERE** | which file it writes to | `my_work/my_game.py` |
| **THE TEST** | how **you** will check it | nine blank squares; clicking alternates; … |

Miss one out and it guesses.

## The same idea, four ways

| | Prompt | What it still has to guess |
|---|---|---|
| 0 | `make a tic tac toe` | Everything. A website? A text game? You cannot check any of it |
| 1 | `make a tic tac toe game in Python` | A window, or words in the Terminal? |
| 2 | `make a tic-tac-toe GUI in Python using tkinter` | The size, the file, and what counts as finished |
| 3 | all seven parts, written out | Nothing — and you can check every word of it |

Every one of these gets you a program. Only the last gets you a program you
can **judge**.

## The prompt, written out

Read it, then write your own. Do not copy it word for word — the writing is
the thinking, and the thinking is the lesson.

```
Write a tic-tac-toe game as a GUI in Python, using tkinter.

What I want to see:
- one window titled Tic-Tac-Toe
- nine buttons in a 3x3 grid, all blank at the start
- a label under the grid showing whose turn it is

How it should behave:
- clicking a blank square puts X, then O, then X...
- clicking a square that is already taken does nothing
- three in a row, in any direction, shows "X wins" or "O wins"
- after somebody has won, clicking does nothing more

How to build it:
- the five parts, with the banner comments
- standard library only, no classes, plain if/else

Write it to my_work/my_game.py

I will test it by:
- nine blank squares at the start
- clicking alternates X and O
- clicking a taken square does nothing
- three in a row across, down and diagonally each say who won
```

Notice there is no code in it anywhere. It is all a description of what you
would see.

## Put the test in the prompt

The last block is the most important and the one everybody skips.

Writing the test forces **you** to decide what "finished" means — and it
tells Cline what finished means too.

> **If you cannot write the test, you do not yet know what you want.**

No amount of asking will fix that. "It looks right" is not a test. "Nine
blank squares" is a test: you can count them. Every line of your test must be
something you can point at on the screen and say yes or no to.

Read your test lines to your partner. If they cannot answer yes or no, it is
not a test yet — it is an opinion.

## Send it

1. **Plan mode.** Paste your prompt. Read the plan it comes back with.
2. **Does the plan match what you asked?** If not, fix the **prompt**.
3. **Switch to Act.** Read the diff. Approve.
4. **Run it**, and work through your own test, line by line.

### If it is wrong

**Do not fix the code by hand.** You are not here to type code.

Roll back with a Checkpoint, work out which of the seven parts you left out,
and send a better prompt. A wrong result is almost always a thin prompt.

Three tries and still wrong? Show your **prompt** to another pair — not your
code. The bug is nearly always in the asking.

## Then make it explain itself

The game works. That does not mean you understand it.
→ **[READING.md](READING.md)**

## When it goes wrong

1. **Does it run at all?** Red text in the Terminal ends with a line number.
2. **Go back to the last version that worked.** Checkpoints.
3. **Change one thing, then run.**
4. **Cut the program in half.** The click, the thinking, or the display?
5. **Make the invisible visible.** Ask for a `print()` of what you are
   guessing about.

Starting over is not step 6. And fixing it by hand is not step 6 either —
fix the prompt.
