#!/usr/bin/env python3
"""
JA05 Launcher - the front door to the lesson files.

It does the terminal work for you, and SHOWS you every command it runs, so
that the terminal stops being a mystery. Every command is printed in amber
before it runs, with its real output underneath, and a Copy button so you can
try it yourself in Terminal when you are ready.

Runs on the Python that comes inside Thonny, so it needs no admin password
and installs nothing.
"""

import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import tkinter as tk
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, font as tkfont

# ---------------------------------------------------------------- settings

REPO_URL = "https://github.com/jackyhui/JA05.git"
REPO_ZIP = "https://codeload.github.com/jackyhui/JA05/zip/refs/heads/main"
REPO_NAME = "JA05"
CONFIG = Path.home() / ".ja05_launcher.json"
THONNY_GLOB = "/Applications/Thonny.app/Contents/Frameworks/Python.framework/Versions/*/bin/python3"
VSCODE_APP = "/Applications/Visual Studio Code.app"
CLINE_ID = "saoudrizwan.claude-dev"

INK = "#1B1B1B"
DARK = "#0B3D2E"
LIGHT = "#EEF5F1"
AMBER = "#F2A900"
GREEN = "#1F8A70"
RED = "#D64545"
GREY = "#6B7280"
CONSOLE_BG = "#14261F"
CONSOLE_FG = "#E6F2EC"

LESSON_RE = re.compile(r"^\d{8}_L\d+$")


# ---------------------------------------------------------------- helpers

def thonny_python():
    """The Python inside Thonny. Prefer the 'Current' symlink."""
    import glob
    found = sorted(glob.glob(THONNY_GLOB))
    if not found:
        return None
    for f in found:
        if "/Current/" in f:
            return f
    return found[-1]


def run_quiet(args, timeout=10):
    """Run a command and return (ok, output). Never raises, never blocks long."""
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return r.returncode == 0, (r.stdout + r.stderr).strip()
    except Exception as exc:
        return False, str(exc)


def git_usable():
    """
    True only if git will actually run.

    On macOS /usr/bin/git exists even with no Command Line Tools, and calling
    it then pops an installer that needs an admin password. 'xcode-select -p'
    tells us the truth without triggering that.
    """
    ok, _ = run_quiet(["xcode-select", "-p"], timeout=5)
    return ok and shutil.which("git") is not None


def lesson_folders(repo: Path):
    if not repo or not repo.is_dir():
        return []
    return sorted([p.name for p in repo.iterdir() if p.is_dir() and LESSON_RE.match(p.name)])


def load_config():
    try:
        return json.loads(CONFIG.read_text())
    except Exception:
        return {}


def save_config(data):
    try:
        CONFIG.write_text(json.dumps(data, indent=2))
    except Exception:
        pass


def find_repo():
    """Look where students actually put it."""
    saved = load_config().get("repo")
    if saved and (Path(saved) / ".git").exists():
        return Path(saved)
    if saved and Path(saved).is_dir() and lesson_folders(Path(saved)):
        return Path(saved)
    for base in (Path.home(), Path.home() / "Desktop", Path.home() / "Documents"):
        cand = base / REPO_NAME
        if cand.is_dir() and (cand / "get_latest.sh").exists():
            return cand
    return None


# ---------------------------------------------------------------- the app

class Launcher:
    def __init__(self, root):
        self.root = root
        self.repo = find_repo()
        self.q = queue.Queue()
        self.busy = False
        self.last_command = ""

        root.title("JA05 Launcher")
        root.geometry("860x640")
        root.minsize(760, 560)
        root.configure(bg="white")

        self.mono = tkfont.Font(family="Menlo", size=12)
        self.mono_small = tkfont.Font(family="Menlo", size=11)
        self.head = tkfont.Font(family="Helvetica", size=16, weight="bold")
        self.body = tkfont.Font(family="Helvetica", size=12)
        self.small = tkfont.Font(family="Helvetica", size=11)

        self._build_header()
        self._build_status()
        self._build_actions()
        self._build_console()

        self.root.after(80, self._drain)
        self.refresh_status()
        self.say("Ready. Nothing has been changed yet.", "ok")

    # ---------------------------------------------------------- layout

    def _build_header(self):
        bar = tk.Frame(self.root, bg=DARK, height=58)
        bar.pack(fill="x")
        bar.pack_propagate(False)
        tk.Label(bar, text="JA05  ·  STEAM and Service Learning", bg=DARK, fg="white",
                 font=self.head).pack(side="left", padx=16)
        self.repo_label = tk.Label(bar, text="", bg=DARK, fg=AMBER, font=self.small)
        self.repo_label.pack(side="right", padx=16)

    def _build_status(self):
        wrap = tk.Frame(self.root, bg="white")
        wrap.pack(fill="x", padx=14, pady=(12, 6))
        tk.Label(wrap, text="What this Mac has", bg="white", fg=INK,
                 font=self.body).pack(anchor="w")
        self.status_box = tk.Frame(wrap, bg=LIGHT, highlightbackground="#C3CFC8",
                                   highlightthickness=1)
        self.status_box.pack(fill="x", pady=(5, 0))
        self.status_rows = {}
        for key, label in [("thonny", "Thonny (Python)"), ("vscode", "VS Code"),
                           ("cline", "Cline extension"), ("git", "git"),
                           ("repo", "JA05 folder")]:
            row = tk.Frame(self.status_box, bg=LIGHT)
            row.pack(fill="x", padx=10, pady=2)
            mark = tk.Label(row, text="…", bg=LIGHT, fg=GREY, font=self.body, width=2)
            mark.pack(side="left")
            tk.Label(row, text=label, bg=LIGHT, fg=INK, font=self.body,
                     width=16, anchor="w").pack(side="left")
            detail = tk.Label(row, text="checking…", bg=LIGHT, fg=GREY,
                              font=self.small, anchor="w")
            detail.pack(side="left", fill="x", expand=True)
            self.status_rows[key] = (mark, detail)

    def _build_actions(self):
        wrap = tk.Frame(self.root, bg="white")
        wrap.pack(fill="x", padx=14, pady=(10, 6))

        top = tk.Frame(wrap, bg="white")
        top.pack(fill="x")
        tk.Label(top, text="Lesson:", bg="white", fg=INK, font=self.body).pack(side="left")
        self.lesson_var = tk.StringVar(value="—")
        self.lesson_menu = tk.OptionMenu(top, self.lesson_var, "—")
        self.lesson_menu.config(font=self.body, bg="white", highlightthickness=1)
        self.lesson_menu.pack(side="left", padx=(6, 14))
        self.btn_choose = tk.Button(top, text="Choose JA05 folder…", font=self.small,
                                    command=self.choose_folder)
        self.btn_choose.pack(side="right")

        row = tk.Frame(wrap, bg="white")
        row.pack(fill="x", pady=(10, 0))
        self.buttons = []

        def add(parent, text, cmd, primary=False):
            b = tk.Button(parent, text=text, font=self.body, command=cmd,
                          highlightbackground="white")
            if primary:
                b.config(font=tkfont.Font(family="Helvetica", size=12, weight="bold"))
            b.pack(side="left", padx=(0, 8))
            self.buttons.append(b)
            return b

        add(row, "Get today's files", self.do_get_latest, primary=True)
        add(row, "Set up this lesson", self.do_setup_lesson)

        row2 = tk.Frame(wrap, bg="white")
        row2.pack(fill="x", pady=(8, 0))
        add(row2, "Open folder", self.do_open_finder)
        add(row2, "Open in VS Code", self.do_open_vscode)
        add(row2, "Open Thonny", self.do_open_thonny)
        add(row2, "Check again", self.refresh_status)

    def _build_console(self):
        wrap = tk.Frame(self.root, bg="white")
        wrap.pack(fill="both", expand=True, padx=14, pady=(12, 6))

        head = tk.Frame(wrap, bg="white")
        head.pack(fill="x")
        tk.Label(head, text="What the computer is actually doing", bg="white",
                 fg=INK, font=self.body).pack(side="left")
        self.copy_btn = tk.Button(head, text="Copy last command", font=self.small,
                                  state="disabled", command=self.copy_command)
        self.copy_btn.pack(side="right")
        tk.Button(head, text="Clear", font=self.small,
                  command=self.clear_console).pack(side="right", padx=(0, 8))

        box = tk.Frame(wrap, bg=CONSOLE_BG)
        box.pack(fill="both", expand=True, pady=(6, 0))
        self.console = tk.Text(box, bg=CONSOLE_BG, fg=CONSOLE_FG, font=self.mono_small,
                               wrap="word", borderwidth=0, highlightthickness=0,
                               insertbackground=CONSOLE_FG, padx=10, pady=8)
        sb = tk.Scrollbar(box, command=self.console.yview)
        self.console.config(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.console.pack(side="left", fill="both", expand=True)
        self.console.tag_config("cmd", foreground=AMBER, font=self.mono)
        self.console.tag_config("ok", foreground="#8FD6A8")
        self.console.tag_config("err", foreground="#F0A9A9")
        self.console.tag_config("note", foreground="#9FB8AD")
        self.console.config(state="disabled")

        tk.Label(self.root, text="Your own work in my_work/ is never touched by anything here.",
                 bg="white", fg=GREEN, font=self.small).pack(pady=(0, 10))

    # ---------------------------------------------------------- console

    def say(self, text, tag="note"):
        self.q.put(("line", text, tag))

    def show_command(self, args, cwd=None):
        pretty = " ".join(args) if isinstance(args, list) else str(args)
        self.last_command = pretty
        # Show the folder we are working in, unless it is a throwaway temp
        # folder, which would only be noise.
        if cwd and not str(cwd).startswith(("/var/folders", "/tmp", "/private/var")):
            self.q.put(("line", "cd " + str(cwd), "cmd"))
        self.q.put(("line", "$ " + pretty, "cmd"))
        self.q.put(("copyable", "", ""))

    def _drain(self):
        try:
            while True:
                kind, text, tag = self.q.get_nowait()
                if kind == "line":
                    self.console.config(state="normal")
                    self.console.insert("end", text.rstrip("\n") + "\n", tag)
                    self.console.see("end")
                    self.console.config(state="disabled")
                elif kind == "copyable":
                    self.copy_btn.config(state="normal")
                elif kind == "done":
                    self.set_busy(False)
                    self.refresh_status()
        except queue.Empty:
            pass
        self.root.after(80, self._drain)

    def clear_console(self):
        self.console.config(state="normal")
        self.console.delete("1.0", "end")
        self.console.config(state="disabled")

    def copy_command(self):
        if not self.last_command:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.last_command)
        self.say("Copied. Paste it into Terminal when you want to try it yourself.", "ok")

    def set_busy(self, busy):
        self.busy = busy
        state = "disabled" if busy else "normal"
        for b in self.buttons:
            b.config(state=state)
        self.btn_choose.config(state=state)

    # ---------------------------------------------------------- running

    def run(self, args, cwd=None, then=None):
        """Run one command, streaming its real output into the console."""
        self.show_command(args, cwd)
        try:
            proc = subprocess.Popen(args, cwd=str(cwd) if cwd else None,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, bufsize=1)
        except Exception as exc:
            self.say("Could not start that command: " + str(exc), "err")
            return False
        for line in proc.stdout:
            self.q.put(("line", line, "note"))
        proc.wait()
        if proc.returncode != 0:
            self.say("That command failed (exit code %d)." % proc.returncode, "err")
            return False
        return True

    def in_thread(self, fn):
        if self.busy:
            return
        self.set_busy(True)

        def wrapper():
            try:
                fn()
            except Exception as exc:
                self.say("Something went wrong: " + str(exc), "err")
                self.say("Tell your teacher, and show them this window.", "err")
            finally:
                self.q.put(("done", "", ""))

        threading.Thread(target=wrapper, daemon=True).start()

    # ---------------------------------------------------------- status

    def refresh_status(self):
        def mark(key, ok, detail):
            m, d = self.status_rows[key]
            m.config(text="✓" if ok else "✗", fg=GREEN if ok else RED)
            d.config(text=detail, fg=INK if ok else RED)

        py = thonny_python()
        if py:
            ok, out = run_quiet([py, "-c",
                                 "import sys,tkinter;print(sys.version.split()[0],'· tkinter',tkinter.TkVersion)"])
            mark("thonny", ok, out if ok else "found, but will not run")
        else:
            mark("thonny", False, "not installed — tell your teacher")

        if os.path.isdir(VSCODE_APP):
            ok, out = run_quiet(["/usr/local/bin/code", "--version"])
            mark("vscode", True, out.splitlines()[0] if ok and out else "installed")
        else:
            mark("vscode", False, "not installed")

        ok, out = run_quiet(["/usr/local/bin/code", "--list-extensions"])
        if ok:
            mark("cline", CLINE_ID in out,
                 "installed" if CLINE_ID in out else "not installed — see CLINE_SETUP.md step 3")
        else:
            mark("cline", False, "cannot check (VS Code command line not set up)")

        g = git_usable()
        mark("git", g, "available" if g else "not available — the zip download will be used instead")

        if self.repo:
            folders = lesson_folders(self.repo)
            newest = folders[-1] if folders else "no lesson folders yet"
            mark("repo", True, "%s  ·  newest: %s" % (self.repo, newest))
            self.repo_label.config(text=str(self.repo))
            self._set_lessons(folders)
        else:
            mark("repo", False, "not found — press Get today's files to download it")
            self.repo_label.config(text="no JA05 folder yet")
            self._set_lessons([])

    def _set_lessons(self, folders):
        menu = self.lesson_menu["menu"]
        menu.delete(0, "end")
        if not folders:
            self.lesson_var.set("—")
            menu.add_command(label="—", command=lambda: self.lesson_var.set("—"))
            return
        for f in folders:
            menu.add_command(label=f, command=lambda v=f: self.lesson_var.set(v))
        if self.lesson_var.get() not in folders:
            self.lesson_var.set(folders[-1])

    def current_lesson(self):
        name = self.lesson_var.get()
        if not self.repo or name in ("", "—"):
            return None
        p = self.repo / name
        return p if p.is_dir() else None

    # ---------------------------------------------------------- actions

    def choose_folder(self):
        chosen = filedialog.askdirectory(title="Where is your JA05 folder?")
        if not chosen:
            return
        p = Path(chosen)
        if not (p / "get_latest.sh").exists() and not lesson_folders(p):
            self.say("That does not look like the JA05 folder. Look for the one "
                     "with the lesson folders inside it.", "err")
            return
        self.repo = p
        cfg = load_config()
        cfg["repo"] = str(p)
        save_config(cfg)
        self.say("JA05 folder set to " + str(p), "ok")
        self.refresh_status()

    def do_get_latest(self):
        self.in_thread(self._get_latest)

    def _get_latest(self):
        if not self.repo:
            self._first_download()
            return
        if git_usable() and (self.repo / ".git").is_dir():
            self._update_with_git()
        else:
            self.say("git is not available on this Mac, so the files will be "
                     "downloaded as a zip instead. That works just as well.", "note")
            self._update_with_zip()

    def _first_download(self):
        target = Path.home() / REPO_NAME
        self.say("You do not have the JA05 folder yet. Getting it now.", "note")
        self.say("It will go in: " + str(target), "note")
        if target.exists():
            self.say("Something is already at that path. Use Choose JA05 folder… "
                     "instead, or ask your teacher.", "err")
            return
        if git_usable():
            if self.run(["git", "clone", REPO_URL, str(target)]):
                self.repo = target
                self._remember()
                self.say("Done. You have the lesson files.", "ok")
            return
        self._download_zip_into(target, fresh=True)

    def _update_with_git(self):
        repo = self.repo
        if not self.run(["git", "fetch", "origin", "main"], cwd=repo):
            self.say("Could not reach GitHub. Check you are on the Wi-Fi, then "
                     "press Get today's files again.", "err")
            return
        ok, changed = run_quiet(["git", "-C", str(repo), "-c", "core.quotepath=off",
                                 "diff", "--name-only", "HEAD"], timeout=20)
        files = [f for f in changed.splitlines() if f.strip()] if ok else []
        if files:
            stamp = datetime.now().strftime("%Y-%m-%d_%H%M")
            save_dir = repo / "my_work" / ("saved_" + stamp)
            self.say("You changed %d file(s). Copying them somewhere safe first:" % len(files), "note")
            self.say("    my_work/saved_" + stamp, "note")
            for f in files:
                src = repo / f
                if src.is_file():
                    dst = save_dir / f
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
                    self.say("    saved  " + f, "note")
        self.run(["git", "checkout", "-f", "main"], cwd=repo)
        if self.run(["git", "reset", "--hard", "origin/main"], cwd=repo):
            self.say("Done. You have the latest files.", "ok")
            self.say("Your own work in my_work/ was not touched.", "ok")

    def _update_with_zip(self):
        self._download_zip_into(self.repo, fresh=False)

    def _download_zip_into(self, target: Path, fresh: bool):
        import tempfile
        tmp = Path(tempfile.mkdtemp(prefix="ja05_"))
        zip_path = tmp / "JA05.zip"
        self.say("Downloading the lesson files. This is a few megabytes, so "
                 "give it a moment.", "note")
        if not self._fetch(REPO_ZIP, zip_path):
            self.say("Could not download the files.", "err")
            self.say("Check you are on the Wi-Fi, then press Get today's files "
                     "again. If it keeps failing, tell your teacher.", "err")
            shutil.rmtree(tmp, ignore_errors=True)
            return
        self.say("Downloaded %.1f MB." % (zip_path.stat().st_size / 1e6), "ok")

        self.say("Unpacking the zip…", "note")
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(tmp)
        roots = [p for p in tmp.iterdir() if p.is_dir() and p.name.startswith(REPO_NAME)]
        if not roots:
            self.say("The download did not look right. Tell your teacher.", "err")
            shutil.rmtree(tmp, ignore_errors=True)
            return
        src_root = roots[0]

        target.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d_%H%M")
        save_dir = target / "my_work" / ("saved_" + stamp)
        copied = saved = 0
        for src in src_root.rglob("*"):
            if not src.is_file():
                continue
            rel = src.relative_to(src_root)
            if rel.parts and rel.parts[0] == "my_work":
                continue                      # never touch their own work
            dst = target / rel
            if dst.exists():
                if dst.read_bytes() == src.read_bytes():
                    continue
                backup = save_dir / rel
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dst, backup)
                saved += 1
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied += 1
        shutil.rmtree(tmp, ignore_errors=True)

        # A zip from GitHub loses the execute bit, so .command files would not
        # open on a double-click and .sh files would not run. Put it back.
        fixed = 0
        for script in list(target.rglob("*.command")) + list(target.rglob("*.sh")):
            if "my_work" in script.parts:
                continue
            try:
                script.chmod(script.stat().st_mode | 0o111)
                fixed += 1
            except Exception:
                pass
        if fixed:
            self.say("Made %d script(s) double-clickable again "
                     "(a zip loses that)." % fixed, "note")

        if saved:
            self.say("You had changed %d file(s). Your copies are safe in "
                     "my_work/saved_%s" % (saved, stamp), "note")
        self.say("Updated %d file(s). Done." % copied, "ok")
        self.say("Your own work in my_work/ was not touched.", "ok")
        if fresh:
            self.repo = target
        self._remember()

    def _fetch(self, url, dest: Path):
        """
        Download a file, and show the real command while doing it.

        curl first: it uses the Mac's own list of trusted certificates and is
        always present. The Python inside Thonny ships its own copy of
        OpenSSL with no certificate list attached, so urllib on its own fails
        with CERTIFICATE_VERIFY_FAILED. certifi, which Thonny also ships, is
        the backup.
        """
        if shutil.which("curl"):
            if self.run(["curl", "-fsSL", "--max-time", "180",
                         "-o", dest.name, url], cwd=dest.parent) and dest.exists():
                return True
            self.say("curl could not fetch it. Trying another way.", "note")

        self.show_command(["python3", "-c", "urllib.request.urlretrieve(...)"])
        try:
            import ssl
            try:
                import certifi
                ctx = ssl.create_default_context(cafile=certifi.where())
            except Exception:
                ctx = ssl.create_default_context()
            with urllib.request.urlopen(url, timeout=180, context=ctx) as resp:
                with open(dest, "wb") as out:
                    shutil.copyfileobj(resp, out)
            return dest.exists()
        except Exception as exc:
            self.say(str(exc), "err")
            return False

    def _remember(self):
        if self.repo:
            cfg = load_config()
            cfg["repo"] = str(self.repo)
            save_config(cfg)

    def do_setup_lesson(self):
        self.in_thread(self._setup_lesson)

    def _setup_lesson(self):
        folder = self.current_lesson()
        if not folder:
            self.say("Pick a lesson from the menu first.", "err")
            return
        py = thonny_python()
        if not py:
            self.say("Thonny was not found, so there is no Python to use. "
                     "Stop here and tell your teacher.", "err")
            return
        self.say("Setting up " + folder.name, "note")
        self.say("Using the Python inside Thonny, so nothing is downloaded and "
                 "no password is needed.", "note")
        venv = folder / ".venv"
        if venv.exists():
            self.say("This lesson already has a .venv. Making it again is safe.", "note")
        if not self.run([py, "-m", "venv", ".venv"], cwd=folder):
            return
        (folder / "my_work").mkdir(exist_ok=True)
        self.run([str(venv / "bin" / "python"), "-c",
                  "import tkinter,sys;print('tkinter works:',tkinter.TkVersion);"
                  "print('python is:',sys.version.split()[0])"], cwd=folder)
        self.say("Done. Now press Open in VS Code.", "ok")

    def do_open_finder(self):
        target = self.current_lesson() or self.repo
        if not target:
            self.say("There is no folder to open yet.", "err")
            return
        self.show_command(["open", str(target)])
        subprocess.Popen(["open", str(target)])

    def do_open_vscode(self):
        target = self.current_lesson()
        if not target:
            self.say("Pick a lesson from the menu first.", "err")
            return
        if not os.path.isdir(VSCODE_APP):
            self.say("VS Code is not installed on this Mac.", "err")
            return
        self.show_command(["open", "-a", "Visual Studio Code", str(target)])
        subprocess.Popen(["open", "-a", "Visual Studio Code", str(target)])
        self.say("Opening the lesson folder — not the whole JA05 folder. "
                 "That is the one that makes Python work properly.", "ok")

    def do_open_thonny(self):
        if not os.path.isdir("/Applications/Thonny.app"):
            self.say("Thonny is not installed on this Mac.", "err")
            return
        self.show_command(["open", "-a", "Thonny"])
        subprocess.Popen(["open", "-a", "Thonny"])


def main():
    root = tk.Tk()
    Launcher(root)
    root.mainloop()


if __name__ == "__main__":
    main()
