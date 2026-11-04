# Setting up — once, at the start

Four steps. Do them in this order. If one fails, stop there and ask — do not
skip ahead.

## 1. Make the project's own box of Python parts

In Finder, open the `20261104_L7` folder and **double-click
`setup_venv.command`**. A Terminal window opens, works for a few seconds,
and should end with:

```
tkinter works: 8.6
python is: 3.14.3
Cline extension: installed
Done. Now open this folder in VS Code.
```

Press any key to close it.

That made two things inside this folder: `.venv` and `my_work`.

**`.venv` is a virtual environment** — this project's own private box of
Python parts. Nothing you install for this project can break anything else on
the Mac, and nothing else can break this. Professionals make one for every
project they start.

It is not already in the folder when you download it, because a virtual
environment is built for *one* Mac: it contains the exact paths to the Python
on that machine. It has to be made on the Mac that will use it. That is why
you double-click, instead of us shipping it to you.

**`my_work` is where everything you make today lives.** `./get_latest.sh`
never touches it, so your game is safe there for the rest of the year.

If it says "Thonny was not found", stop and tell your teacher.

## 2. Open the folder in VS Code

**File > Open Folder**, then choose **`20261104_L7`**. Not the `JA05`
folder. This exact folder, or nothing below will work.

Bottom right of the window should say `.venv (3.14.3)`. If it says anything
else: `Cmd+Shift+P`, type `Python: Select Interpreter`, choose the one with
`.venv` in its path.

## 3. Install the Cline extension

VS Code may pop up a box saying *this folder has extension recommendations* —
if it does, click **Install**, and you are done.

If it does not:

1. Click the **Extensions** icon in the left-hand bar (four squares), or
   press `Cmd+Shift+X`.
2. Type **Cline** in the search box.
3. Pick the one published by **saoudrizwan** — there are copycats with
   similar names, so check the publisher.
4. Click **Install**.
5. A new icon appears in the left-hand bar. That is Cline.

If the search finds nothing, you are offline or the school filter is blocking
the extension shop. Tell your teacher rather than hunting for a download.

## 4. Point Cline at the school's AI server

Click the Cline icon, then the **gear** for settings.

| Field | What to put |
|---|---|
| API Provider | **OpenAI Compatible** |
| Base URL | `https://llm.carmelss.edu.hk/v1` |
| API Key | **your own key**, handed to you by your teacher |
| Model ID | `go/deepseek-v4.1-flash` |

Then **Done**. Type `hello` in the Cline box. If it answers, you are ready.

Two things to get exactly right: the Base URL ends in **`/v1`**, and the
Model ID has a **slash** in it. A wrong Base URL looks exactly like a broken
internet connection and will waste your whole lesson.

### Your key is a password

It is yours. It is not a secret you share, and it is not a secret you hide in
a file either:

- Type it into **this settings box only**. VS Code keeps it somewhere safe.
- Never put it inside a `.py` file. Never put it in a comment.
- Never send it to anyone, including a classmate who says they lost theirs.
- Everything you ask costs the school a little money, and it is logged
  against your key. Not a reason to be scared. A reason to ask for things on
  purpose rather than by accident.

If Cline says `401`, your key is wrong or has a space in it. If it says
`model not found`, check the Model ID. Ask your teacher.

## Before you type anything into Cline

Turn **Checkpoints** on, and make sure the switch near the message box says
**Plan**, not Act. Plan mode cannot change your files — that is where you
start every round. [PROMPTS.md](PROMPTS.md) explains the rest.
