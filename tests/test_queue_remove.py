import importlib.util
import os

import pytest

# Load core/queue.py directly so the test does not need the bot's heavy deps.
_path = os.path.join(os.path.dirname(__file__), "..", "core", "queue.py")
_spec = importlib.util.spec_from_file_location("queue_under_test", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Queue = _mod.Queue


def make(n=3):
    q = Queue()
    for i in range(n):
        q.put_nowait(f"song{i + 1}")
    return q


def test_remove_middle():
    q = make()
    assert q.remove(1) == "song2"
    assert list(q) == ["song1", "song3"]
    assert q.qsize() == 2


def test_remove_out_of_range():
    q = make()
    with pytest.raises(IndexError):
        q.remove(3)
    with pytest.raises(IndexError):
        q.remove(-1)
    assert len(q) == 3
