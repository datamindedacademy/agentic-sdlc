"""The hidden material, sealed: one encrypted archive in the repo, opened with the course key.

The repo is public, but the specs of later checkpoints, the hidden tests and the reference solutions must not be
readable by anyone who didn't take the course, and must stay out of training corpora (the benchmark asks for that).
So they live in `course/hidden.tar.gz.enc`, encrypted with AES-256 and a key derived from the course key with
PBKDF2. The trainer hands the key out on the day; participants keep it.

It uses the `openssl` command line (OpenSSL 3 in the Codespace, LibreSSL on macOS: both read each other's
files), so a trainer can also open the archive by hand:

    openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 -in course/hidden.tar.gz.enc | tar xz
"""

from __future__ import annotations

import getpass
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

SEALED = Path(__file__).resolve().parent / "hidden.tar.gz.enc"
OPENSSL = ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "600000", "-md", "sha256"]
SKIP = {"__pycache__", ".DS_Store", ".pytest_cache"}


class WrongKey(Exception):
    """The key doesn't open the archive."""


def _openssl(args: list[str], key: str) -> subprocess.CompletedProcess:
    if not shutil.which("openssl"):
        raise RuntimeError("`openssl` is not installed; it is needed to open the hidden material")
    # The key goes through the environment of this one child process: never on a command line, never in a file.
    return subprocess.run([*OPENSSL, *args, "-pass", "env:COURSE_KEY"], env={**os.environ, "COURSE_KEY": key},
                          capture_output=True, check=False)


def seal(problems: Path, key: str, out: Path | None = None) -> None:
    """Pack the `problems/` folder and encrypt it into `out`."""
    if not (problems / "LICENSE").exists():
        raise ValueError(f"{problems} doesn't look like the problems folder (no LICENSE)")
    with tempfile.TemporaryDirectory() as tmp:
        tar = Path(tmp) / "h.tar.gz"
        with tarfile.open(tar, "w:gz") as t:
            t.add(problems, arcname="problems", filter=lambda i: None if Path(i.name).name in SKIP else i)
        r = _openssl(["-salt", "-in", str(tar), "-out", str(out or SEALED)], key)
        if r.returncode != 0:
            raise RuntimeError(f"openssl failed: {r.stderr.decode(errors='replace').strip()}")


def unseal(key: str, dest: Path, sealed: Path | None = None) -> Path:
    """Decrypt `sealed` and unpack its problems/ folder to `dest`. Raises WrongKey when the key doesn't fit."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        tar = Path(tmp) / "h.tar.gz"
        r = _openssl(["-d", "-in", str(sealed or SEALED), "-out", str(tar)], key)
        # A wrong key nearly always fails openssl's padding check; the rare one that passes yields no valid archive.
        if r.returncode != 0 or not tarfile.is_tarfile(tar):
            raise WrongKey
        try:
            with tarfile.open(tar) as t:
                t.extractall(tmp, filter="data")
        except (tarfile.TarError, EOFError, OSError) as e:
            raise WrongKey from e
        if not (Path(tmp) / "problems").is_dir():
            raise WrongKey
        shutil.move(str(Path(tmp) / "problems"), dest)
    return dest


def ask_key(prompt: str = "Course key (from your trainer): ") -> str:
    """The course key: from COURSE_KEY (tests, trainers) or typed in, without echo, at the terminal."""
    if key := os.environ.get("COURSE_KEY"):
        return key
    if not sys.stdin.isatty():
        raise RuntimeError("the hidden material needs the course key. Run this in a terminal and type the key "
                           "your trainer gives you")
    return getpass.getpass(prompt).strip()


if __name__ == "__main__":
    # Trainers: python3 course/sealed.py <path/to/problems>   re-seals course/hidden.tar.gz.enc
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    k = ask_key("Course key: ")
    if not os.environ.get("COURSE_KEY") and getpass.getpass("Again: ").strip() != k:
        sys.exit("The keys don't match.")
    seal(Path(sys.argv[1]), k)
    print(f"Sealed {sys.argv[1]} into {SEALED}")
