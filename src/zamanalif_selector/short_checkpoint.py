"""Private, atomic checkpoints for a single short selection run."""

from contextlib import contextmanager
import fcntl
import json
import os
from tempfile import TemporaryDirectory


@contextmanager
def locked(directory):
    with (directory / ".short.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(
                f"Another short selection is running in {directory}"
            ) from None
        yield


def save(path, data):
    # Preserve dictionary order: the heap's feature sums must round identically.
    with TemporaryDirectory(dir=path.parent) as temp:
        tmp = os.path.join(temp, "checkpoint")
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, separators=(",", ":"))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)


def load(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def signature(config):
    return json.dumps(config, sort_keys=True, separators=(",", ":"))
