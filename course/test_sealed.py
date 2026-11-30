"""The sealed hidden material (course/sealed.py) and how `make start` opens it. Run: uvx pytest course -q"""

import pytest

import course
import sealed


@pytest.fixture
def problems(tmp_path):
    root = tmp_path / "src" / "problems"
    (root / "database_migration" / "tests").mkdir(parents=True)
    (root / "LICENSE").write_text("Apache-2.0")
    (root / "database_migration" / "checkpoint_2.md").write_text("# Checkpoint 2: secret\n")
    (root / "database_migration" / "tests" / "test_checkpoint_1.py").write_text("def test_a():\n    pass\n")
    (root / "database_migration" / "__pycache__").mkdir()
    (root / "database_migration" / "__pycache__" / "x.pyc").write_bytes(b"\0")
    return root


@pytest.fixture
def archive(tmp_path, problems, monkeypatch):
    out = tmp_path / "hidden.tar.gz.enc"
    sealed.seal(problems, "right key", out)
    monkeypatch.setattr(sealed, "SEALED", out)
    return out


def test_seal_then_unseal_gives_back_the_same_files(tmp_path, problems, archive):
    dest = sealed.unseal("right key", tmp_path / "cache" / "problems")
    assert (dest / "database_migration" / "checkpoint_2.md").read_text() == "# Checkpoint 2: secret\n"
    assert (dest / "LICENSE").exists()
    assert not (dest / "database_migration" / "__pycache__").exists()


def test_the_archive_reveals_nothing_without_the_key(archive):
    data = archive.read_bytes()
    assert data.startswith(b"Salted__")
    assert b"secret" not in data and b"test_a" not in data


@pytest.mark.parametrize("key", ["wrong key", "right key ", "", "Right key"])
def test_a_wrong_key_unpacks_nothing(tmp_path, archive, key):
    dest = tmp_path / "cache" / "problems"
    with pytest.raises(sealed.WrongKey):
        sealed.unseal(key, dest)
    assert not dest.exists()
    assert list(dest.parent.iterdir()) == []  # no half-decrypted leftovers


def test_seal_refuses_a_folder_that_isnt_the_problems(tmp_path):
    with pytest.raises(ValueError):
        sealed.seal(tmp_path, "k", tmp_path / "x.enc")


def test_problems_unseals_once_and_then_uses_the_cache(tmp_path, archive, monkeypatch, capsys):
    monkeypatch.delenv("COURSE_PROBLEMS", raising=False)
    monkeypatch.setattr(course, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(sealed, "KEY", "right key")
    p = course.problems()
    assert (p / "database_migration" / "checkpoint_2.md").exists()
    assert "Unsealed" in capsys.readouterr().out
    monkeypatch.setattr(sealed, "KEY", "wrong key")  # not opened again: the cache is there
    assert course.problems() == p


def test_problems_with_a_wrong_key_stops_with_a_clear_message(tmp_path, archive, monkeypatch):
    monkeypatch.delenv("COURSE_PROBLEMS", raising=False)
    monkeypatch.setattr(course, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(sealed, "KEY", "wrong key")
    with pytest.raises(SystemExit, match="doesn't open"):
        course.problems()
    assert not (tmp_path / "cache" / "problems").exists()


def test_the_committed_archive_is_encrypted_and_opens_with_the_public_key(tmp_path):
    data = sealed.SEALED.read_bytes()
    assert data.startswith(b"Salted__"), "course/hidden.tar.gz.enc must be the encrypted archive"
    assert b"checkpoint_" not in data and b"def test_" not in data
    dest = sealed.unseal(sealed.KEY, tmp_path / "problems")
    for track in course.TRACKS.values():
        for n in range(1, track["max"] + 1):
            assert (dest / track["problem"] / f"checkpoint_{n}.md").exists()
            assert (dest / track["problem"] / "tests" / f"test_checkpoint_{n}.py").exists()


def test_without_openssl_make_start_says_what_is_missing(tmp_path, archive, monkeypatch):
    monkeypatch.delenv("COURSE_PROBLEMS", raising=False)
    monkeypatch.setattr(course, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(sealed.shutil, "which", lambda name: None)
    with pytest.raises(SystemExit, match="openssl"):
        course.problems()
