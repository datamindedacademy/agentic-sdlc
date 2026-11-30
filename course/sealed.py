"""The hidden material, sealed: one encrypted archive in the repo.

The repo is public, but the specs of later checkpoints, the hidden tests and the reference solutions must not sit
in it as plain text: the benchmark asks that its problems stay out of public copies and training corpora. So they
live in `course/hidden.tar.gz.enc`, encrypted with AES-256 and a key derived from KEY below with PBKDF2.

The key is public on purpose. The encryption keeps crawlers and bots from reading the material, not people: `make
start` opens it without asking, and anyone can open it by hand. What keeps the agent away is the guard and the
leak check (docs/hidden-material.md), as before.

It uses the `openssl` command line (OpenSSL 3 in the Codespace, LibreSSL on macOS: both read each other's files):

    openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 -pass pass:<KEY> -in course/hidden.tar.gz.enc | tar xz
"""

from __future__ import annotations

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
KEY = "87ee-6pfn-r54c-pek8-334c"  # public on purpose, see above


class WrongKey(Exception):
    """The key doesn't open the archive."""


def _openssl(args: list[str], key: str) -> subprocess.CompletedProcess:
    if not shutil.which("openssl"):
        raise RuntimeError("`openssl` is not installed; it is needed to open the hidden material")
    # The key goes in through the child's environment, so it doesn't end up on a command line in a session log.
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


if __name__ == "__main__":
    # Trainers: python3 course/sealed.py <path/to/problems>   re-seals course/hidden.tar.gz.enc with KEY
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    seal(Path(sys.argv[1]), KEY)
    print(f"Sealed {sys.argv[1]} into {SEALED}")
