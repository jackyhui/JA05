# JA05 Launcher

A small desktop app that does the Terminal work for students — and **shows
them every command while it does it**.


## Why it exists

Students were losing lesson time to the Terminal: wrong folder, typo in a
path, no idea what an error meant. The launcher removes that tax without
hiding what is going on. Every command is printed in amber before it runs,
with its real output underneath, and a **Copy last command** button so a
student can paste it into Terminal when they are ready to try it themselves.

A button that silently does magic teaches nothing. A button that shows its
working teaches the Terminal better than the Terminal does, because nothing
is at stake.

## For students

Double-click **`JA05.command`**. That is the whole instruction.

It runs on the Python inside Thonny, so there is nothing to install and no
password to type.

## What it does

- **Checks this Mac**: Thonny, VS Code, the Cline extension, git, and whether
  the JA05 folder exists — with a tick or a cross and a plain-English reason.
- **Get today's files** — fetches the newest lesson. Anything the student
  changed is copied into `my_work/saved_<date>/` first.
- **Set up this lesson** — builds the `.venv` for the chosen lesson folder
  using Thonny's Python, and creates `my_work/`.
- **Open folder / Open in VS Code / Open Thonny** — and it opens the *lesson*
  folder in VS Code, not the whole repo, which is the mistake that costs the
  most time.

`my_work/` is never touched by any of it.

## It does not need git

macOS ships a `git` stub that, on a Mac without Command Line Tools, pops an
installer needing an **admin password** a student does not have. The launcher
checks with `xcode-select -p` first, which does not trigger that prompt.

If git is missing it downloads the repo zip from `codeload.github.com`
instead and merges it in, skipping `my_work/` and backing up any file it is
about to overwrite. So it works on a freshly imaged Mac, which
`get_latest.sh` does not.

Downloads go through **`curl`**, not `urllib`. The Python inside Thonny ships
its own OpenSSL with no certificate list attached, so `urllib` fails with
`CERTIFICATE_VERIFY_FAILED`; `curl` uses the Mac's own trust store. `certifi`
is the fallback.

## Deploying it

The launcher cannot live only inside `JA05`, because one of its jobs is to
download `JA05` in the first place. Put both files somewhere stable — Intune
to `/Users/Shared/JA05 Launcher/`, with an alias on the Desktop — and keep
this copy under version control as the source of truth.

Both files must stay together in the same folder, and `JA05.command` needs
its execute bit (`chmod +x`).

## Fallback

`get_latest.sh` still works exactly as before. If the launcher ever breaks
mid-lesson, that is the other door — say so on a slide.

## Tested

- git path: a clone three commits behind updated to the newest lesson; a
  modified tracked file was backed up to `my_work/saved_<date>/` with its
  contents intact, and the student's own `my_work/my_game.py` was untouched.
- zip path: a folder with no `.git` at all pulled 8.2 MB, updated 59 files
  including hidden ones like `.clinerules`, backed up what it overwrote, left
  `my_work/` alone, and created no `.git`.
