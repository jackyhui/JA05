# Making it explain itself — and checking the explanation

Your game works. That does not mean you understand it, and understanding it
is the part you are graded on.

## Four questions, in this order

Add **"do not change the code"** to every one of them. You are asking a
question, not asking for a rewrite.

### 1. The map

```
Explain my_work/my_game.py section by section, using the five part
names. One sentence each. Do not change the code.
```

Now you know roughly where everything lives.

### 2. The memory

```
Which variables does this program remember between one click and the
next, and what does each one hold? Do not change the code.
```

This is last lesson's idea — state — in a new place. It is usually three or
four lines, and those lines are the whole game.

### 3. One line

```
Explain line 34. What would break if it was not there?
Do not change the code.
```

Pick a line you genuinely cannot read. There will be several. That is normal
and it is exactly what this question is for.

### 4. A choice

```
Why did you use a list for the board instead of nine separate
variables? Do not change the code.
```

This one asks **why**, not what. Harder, and more useful — it is how you
learn what good code looks like.

## Read in this order — not top to bottom

Never start at line 1 and grind down. Code is not a story.

1. **Find the five banners.** Now you have a map.
2. **Find THE MEMORY.** Those few lines are the whole game.
3. **Read the function NAMES only.** What jobs exist?
4. **Pick the one that matters.** Read that one properly.
5. **Find where it gets called.** A function nobody calls does nothing.

Five minutes of this beats twenty minutes of reading top to bottom.

## An explanation can be wrong too

> **The explanation came out of the same machine as the code. It is not
> proof. It is a claim.**

This is the most grown-up idea in the lesson. A confident, well-written,
completely wrong explanation looks exactly like a correct one.

### Three ways to check a claim

1. **Read the line yourself.** Does the code actually say what it claims?
2. **Break it on purpose.** It says this line stops a taken square being
   reused? Delete the line and click a taken square. Was it telling the
   truth? Then undo.
3. **Test the thinking on its own.** No window, no mouse:

   ```
   Show me how to test the winner function by setting the board by hand
   and printing the result, without clicking anything. Do not change the
   game.
   ```

## Three warning signs

- **A line you cannot explain.** The rule: you do not keep it.
- **Something you did not ask for.** It guessed. It may have guessed wrong
  somewhere you have not looked.
- **A whole file rewritten** when you asked a question. Reject it.

## Before you say you are finished

1. **Can I say what every line does?** Not most lines. Every line.
2. **Did my own test pass — all of it?** The test you wrote before you sent
   the prompt.
3. **Did I try to break it?** Click a taken square. Click after somebody won.
   Fill the whole board.

> **A game you cannot explain is worth less than a prompt you can defend.**
