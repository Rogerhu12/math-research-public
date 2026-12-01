"""Extend the auxiliary rim Jacobian to the requested nonlinear cap modes."""
import json
from pathlib import Path
import sys

SCRIPTS = Path(__file__).resolve().parents[2]
CAP = SCRIPTS / "resume_605683e0/q20"
sys.path.insert(0, str(CAP))
sys.path.insert(0, str(SCRIPTS / "geometry_605683e0_cone/soft_turns"))
import audit
import regular_joint
from polar_shoulder import provider
from regular_cap_darboux import METRIC, digest, write
from regular_cap_factory import RegularDiskMetric


def install(path):
    native, original = provider()
    spec = RegularDiskMetric.read(CAP / "regular_cap_config.json", METRIC)
    prefix = len(native["linearSlope"])
    total = 48
    derivatives = spec.linear_slopes(total)
    # Preserve every recorded low-mode value. The actual nonlinear DN
    # replaces this background Jacobian on every physical boundary evaluation.
    assert prefix == 24 and all(value > 0 for value in derivatives)
    data = {**native["parameters"], "modes": list(range(2, 2 * total + 1, 2)),
            "D": native["linearSlope"] + derivatives[prefix:], "original_sha256": digest(original),
            "regular_disk_sha256": spec.sha256,
            "independent_low_mode_absolute_difference": max(
                abs(x - y) for x, y in zip(derivatives, native["linearSlope"]))}
    path = Path(path)
    if path.exists():
        assert json.loads(path.read_text()) == data
    else:
        write(path, data)
    packet = {**native, "parameters": data, "modes": data["modes"], "linearSlope": data["D"]}
    regular_joint.provider = lambda: (packet, path)
    ordinary = audit.source_port

    def read(meta):
        if meta["port_file_sha256"] != digest(path):
            return ordinary(meta)
        assert meta["config_sha256"] == data["full_config_sha256"]
        return packet

    audit.source_port = read
