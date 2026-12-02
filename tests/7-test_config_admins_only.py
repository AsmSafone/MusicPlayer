import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def admins_only(value):
    env = {"PATH": os.environ["PATH"], "API_ID": "1", "API_HASH": "x", "SESSION": "x"}
    if value is not None:
        env["ADMINS_ONLY"] = value
    out = subprocess.check_output(
        [sys.executable, "-c", "from config import config; print(config.ADMINS_ONLY)"],
        cwd=ROOT, env=env,
    )
    return out.decode().strip()


def test_false_string_is_false():
    assert admins_only("False") == "False"
    assert admins_only("false") == "False"


def test_unset_is_false():
    assert admins_only(None) == "False"


def test_true_string_is_true():
    assert admins_only("True") == "True"
    assert admins_only("true") == "True"
