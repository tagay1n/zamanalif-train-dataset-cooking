"""One live bar at a time, with durable milestones even in redirected logs."""

import sys
import time

from .progress import cli_progress


class ShortProgress:
    def __init__(self, quiet=False):
        self.quiet = quiet
        self.started = time.monotonic()

    def log(self, message):
        if not self.quiet:
            elapsed = int(time.monotonic() - self.started)
            print(
                f"[{elapsed // 3600:02}:{elapsed // 60 % 60:02}:{elapsed % 60:02}] {message}",
                file=sys.stderr,
                flush=True,
            )

    def track(self, rows, label, total=None, detail=None):
        if self.quiet:
            yield from rows
            return
        self.log(f"{label} started" + (f" ({total:,})" if total is not None else ""))
        live = sys.stderr.isatty()
        started = last_log = time.monotonic()
        next_update = started
        done = 0

        def summary():
            count = f"{done:,}" if total is None else f"{done:,}/{total:,}"
            elapsed = time.monotonic() - started
            rate = f"  {done / elapsed:,.1f}/s" if elapsed >= 1 else ""
            return count + (f"  {detail()}" if detail else "") + rate

        with cli_progress(quiet=not live) as bar:
            task = bar.add_task(label, total=total)
            for row in rows:
                yield row
                done += 1
                now = time.monotonic()
                if now >= next_update:
                    if live:
                        bar.update(task, completed=done, summary=summary())
                    elif now - last_log >= 30:
                        self.log(f"{label}  {summary()}")
                        last_log = now
                    next_update = now + 0.2
            bar.update(task, completed=done, total=done, summary=summary())
        self.log(f"{label} finished  {summary()}  ({time.monotonic() - started:.1f}s)")
