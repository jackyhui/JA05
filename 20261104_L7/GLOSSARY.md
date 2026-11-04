# The words you need, to ask for what you want

You cannot ask for something you have no word for.

"Make a tic-tac-toe thing" is not checkable. "Make a **GUI** with nine
**buttons** in a 3x3 **grid**, using **tkinter**" is. Same idea in your head —
but only one of them can be judged when it comes back.

These are the words for today. You do not have to memorise them. You have to
be able to **find** the right one when you are writing a prompt.

## About programs with windows

| Word | What it means |
|---|---|
| **GUI** | Graphical User Interface. A program you click, with a window — not one that only prints text. Say it out loud as "goo-ey" |
| **tkinter** | The toolkit, built into Python, that makes windows. You get it for free, nothing to install |
| **widget** | Any single thing inside a window: a button, a label, a slider. Nine buttons = nine widgets |
| **window** | The box everything sits in. In code it is usually called `root` |
| **label** | Text on the screen that you cannot type into |
| **button** | A widget you click |
| **grid** | Placing widgets in rows and columns. A 3x3 grid is exactly what a tic-tac-toe board is |
| **event** | Something that happens: a click, a key press, a timer going off |
| **callback** | A function you hand over now, to be run later, when an event happens |
| **mainloop** | The loop tkinter runs for you. It waits for events and calls your callbacks. It is today's `while True` |

## About programs in general

| Word | What it means |
|---|---|
| **function** | A named piece of thinking you can call by name |
| **list** | An ordered box of values. `board[0]` is the first one |
| **state** | What the program remembers between one event and the next |
| **global** | Written inside a function: "change the variable made outside me, do not make a new one" |
| **module / library** | Code somebody else wrote, that you `import` |
| **standard library** | The libraries that come with Python. tkinter is one. Nothing to install |
| **virtual environment** (venv) | This project's own private box of Python parts |

## About working with the AI

| Word | What it means |
|---|---|
| **prompt** | What you type to the AI |
| **Plan mode** | Cline can read and talk, but **cannot change any file** |
| **Act mode** | Cline can change files and run commands |
| **diff** | The before-and-after view of a change. Green added, red removed |
| **Approve / Reject** | Nothing is written to your file until you press Approve |
| **checkpoint** | A saved point you can roll the file back to |

## Use them

Bad, because no word in it can be checked:

> make a tic tac toe

Better, because every word is a thing you can point at on the screen:

> Make a **GUI** with **tkinter**. One **window** titled Tic-Tac-Toe,
> containing nine **buttons** in a 3x3 **grid**, each showing a blank space.

When you do not know the word, say what you would **see** instead:
"the thing at the bottom that shows whose turn it is" works perfectly well.
Describing it is always better than guessing a word you are not sure of.
