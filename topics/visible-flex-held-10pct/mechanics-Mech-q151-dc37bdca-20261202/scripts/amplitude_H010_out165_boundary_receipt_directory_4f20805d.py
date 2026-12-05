"""Resume the H010 outgoing 165-degree iterate and write the original boundary-replay receipt."""
import argparse
from pathlib import Path

import amplitude_H010_actual_phase_history_from_mapped_checkpoint_4f20805d as previous


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--out", required=True, type=Path)
    args, _ = parser.parse_known_args()
    # A restored prefix already holds the evaluated boundary points. Its
    # compact archive can omit the dedicated receipt directory.
    (args.out / "boundary_replay").mkdir(parents=True, exist_ok=True)
    previous.transport.bind(previous.main, __file__=str(Path(__file__).resolve()))()
