"""Five new weak-Cartan increments on the saved physical Bunch--Kaufman factors."""
import argparse
import json
from pathlib import Path

import numpy as np
import material_terminal_bk_physical_responses as bk


LoadsWithUnitPorts = bk.Loads


class IncrementLoads:
    def __init__(self, root, nodes):
        if root is None:
            raise ValueError("the five signed increments are required")
        expected = {
            "body.npy": "95113bdb4a6115964ef70c7bab98da87b6c93f58a3a29e28aa5b5c1355145da9",
            "cut.npy": "a8f51b6437aa680659fad554c166a4fc60d527197d13c42b7371034a35837a34",
            "nodes.npy": bk.NODE_SHA,
        }
        summary = json.loads((root / "summary.json").read_text())
        if any(summary["files"][name] != sha for name, sha in expected.items()):
            raise ValueError("unexpected physical increment")
        # This loader checks the member digests, dimensions, mesh and scaling.
        # Discard the three built-in unit ports before *any* element action.
        original = LoadsWithUnitPorts(root, nodes)
        if original.k != 8 or not original.normal[3:].all() or original.ports[:, 3:].any():
            raise ValueError("expected five normal right hand sides with zero gauges")
        self.k = self.cols = 5
        self.kind = original.kind[3:]
        self.names = original.names[3:]
        self.normal = original.normal[3:]
        self.data = original.data
        self.scale = original.scale[3:]
        self.cut = original.cut[:, :, 3:]
        self.ports = original.ports[:, 3:]
        self.body = self

    def __getitem__(self, key):
        i, j = key if isinstance(key, tuple) else (key, slice(None))
        values = self.data[i, j] * self.scale
        if not np.isfinite(values).all():
            raise ValueError("nonfinite incremental weak load")
        return values


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    for mode, paths in {
        "forward": ("input", "bk", "loads", "out"),
        "backward": ("input", "bk", "loads", "out", "solution", "forward"),
        "join": ("south", "north", "out", "meeting"),
        "merge": ("south", "north", "out"),
    }.items():
        child = commands.add_parser(mode)
        for name in paths:
            child.add_argument("--" + name, type=Path, required=True)
        if mode in ("forward", "backward"):
            child.add_argument("--side", choices=("south", "north"), required=True)
    args = parser.parse_args()
    actions = {"forward": bk.forward, "backward": bk.backward, "join": bk.join, "merge": bk.merge}
    bk.Loads = IncrementLoads
    actions[args.command](args)


if __name__ == "__main__":
    main()
