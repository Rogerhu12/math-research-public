"""Expand the command of an archived R82 plan from its corresponding run.

Run python notes/restore_plan_command.py path-to-plan.json to print the
original plan. The companion resource log includes the executable, paths,
all numerical options and the exit status. Neither input is modified.
"""
import json
import sys
from pathlib import Path


def restore(plan):
    raw = plan.read_bytes()
    obj = json.loads(raw)
    if "command_from" not in obj:
        return raw
    companion = plan.with_name(obj["command_from"])
    argv = json.loads(companion.read_bytes())["command"]
    restored = {("command" if key == "command_from" else key):
                (argv if key == "command_from" else value)
                for key, value in obj.items()}
    return (json.dumps(restored, indent=2) + "\n").encode()


if __name__ == "__main__":
    sys.stdout.buffer.write(restore(Path(sys.argv[1])))
