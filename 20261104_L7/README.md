# Lesson 7 — Reading code you did not write

4 November 2026.

Two halves today.

**First half: finish the noise meter.** Same board, same cables, same files
as last lesson. Get `step3_noise_counter.py` counting loud moments properly,
then try `step4_lcd_report.py`.

**Second half: the board goes away.** You build a tic-tac-toe game that runs
on the Mac — except **you are not going to type it**. Cline, an AI, types it.
You decide what to ask for, read what comes back, and judge whether it is any
good.

That is the harder job, and it is the one worth learning.

## Why you are not typing the code

Because you can already type code. What you cannot yet do is look at fifty
lines somebody else wrote and say *this bit is wrong*. By the end of today
you will have done that at least once, on purpose.

> **Vibe coding is not a replacement for thinking and learning.**
>
> **It extends what you can do beyond what you could do on your own.**
>
> **But you must be able to judge how well it did.**

**The standing rule:** if you cannot say what a line does, you do not keep it.

## Getting started

| Step | What you do | Where |
|---|---|---|
| 1 | Double-click **`setup_venv.command`** | Finder |
| 2 | **File > Open Folder** → `20261104_L7` | VS Code |
| 3 | Install the **Cline** extension | VS Code |
| 4 | Point Cline at the school's AI server | Cline settings |

All four, with what to do when each one goes wrong:
**[CLINE_SETUP.md](CLINE_SETUP.md)**

## The four files you actually use

| File | What it is for |
|---|---|
| [GLOSSARY.md](GLOSSARY.md) | The words. Read this **first** |
| [PROMPTS.md](PROMPTS.md) | How to write the prompt. The seven parts |
| [READING.md](READING.md) | Making Cline explain it, and checking the explanation |
| [CLINE_SETUP.md](CLINE_SETUP.md) | Setting up, and fixing setup |

Everything you and Cline make goes in **`my_work/`**. `./get_latest.sh` never
touches that folder, so your game survives every future lesson.

## The words come first

You cannot ask for something you have no word for.

> make a tic tac toe

is not checkable. Nothing in it can be pointed at.

> Make a **GUI** with **tkinter**: one **window** titled Tic-Tac-Toe, with
> nine **buttons** in a 3x3 **grid**, each showing a blank space.

is checkable — every word is a thing you can see on the screen and count.
Same idea in your head. Only one of them can be judged when it comes back.

[GLOSSARY.md](GLOSSARY.md) has the ones you need: GUI, tkinter, widget,
window, label, button, grid, event, callback, mainloop, state, global.

## The shape of the second half

1. **Learn the words.** [GLOSSARY.md](GLOSSARY.md). You cannot ask for what
   you have no word for.
2. **Write one prompt** — a real specification, with all seven parts,
   including how you will test it. This is the hard part and the whole point.
3. **Send it in Plan mode.** Read the plan. Fix the prompt, not the code.
   Act. Run it. Work through your own test.
4. **Make Cline explain what it wrote** — section by section, then one line
   at a time. [READING.md](READING.md).
5. **Check the explanation.** It came from the same machine as the code. It
   is a claim, not proof.

If the game is wrong, you do not fix the code by hand. You work out which
part of your prompt was thin, and you ask better.

## The three questions, before every Approve

1. **Can I say what every new line does?** If no → Reject.
2. **Did it touch only the part I expected?**
3. **Did my test pass — and did I then try to break it?**

Rejecting three times and getting it right beats approving once and hoping.
That is the better mark today.

## The five parts, still

Every program Cline writes for you today is built the same way as everything
you wrote last lesson. That is not an accident — it is in the rules file
Cline reads:

```
# ===== 1. SETUP: the window and the widgets =====
# ===== 2. NUMBERS YOU CAN CHANGE =====
# ===== 3. FUNCTIONS: the thinking =====
# ===== 4. THE MEMORY: made once, outside the functions =====
# ===== 5. THE LOOP: tkinter owns it =====
```

Knowing this map is what lets you read fifty unfamiliar lines in two minutes.
Before you send a prompt, **predict which part it will change**. Then check.

## The loop did not disappear

Last lesson every program ended with `while True:` and `time.sleep(0.1)`.
Today there is no `while True` anywhere, and the program still runs forever.

The loop is still there — **tkinter owns it**. `root.mainloop()` is the loop.
You do not write it; you hand tkinter the functions it should call, and it
calls them when something happens: a click, or a timer.

That is the one genuinely new idea in the Python half.

## When it goes wrong

Same ladder as last lesson. It does not change because a machine wrote the
code.

1. **Does it run at all?** Red text in the Terminal ends with a line number.
2. **Go back to the last version that worked.** That is what Checkpoints are
   for. Turn them on before you use Act mode.
3. **Change one thing, then run.**
4. **Cut the program in half.** Is it the click, the thinking, or the
   display?
5. **Make the invisible visible.** Ask for a `print()` of what you are
   guessing about.

Starting over is not step 6.
