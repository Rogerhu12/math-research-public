"""Extend the auxiliary rim Jacobian to the requested nonlinear cap modes."""
import json
import math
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


def bind(path, data, native):
    packet = {**native, "parameters": data, "modes": data["modes"], "linearSlope": data["D"]}
    regular_joint.provider = lambda: (packet, path)
    ordinary = audit.source_port

    def read(meta):
        if meta["port_file_sha256"] != digest(path):
            return ordinary(meta)
        if meta["config_sha256"] != data["full_config_sha256"]:
            raise ValueError("The physical shoulder names a different metric configuration")
        return packet

    audit.source_port = read


def install_recorded(path, expected_sha256):
    """Install every archived binary64 auxiliary slope after verifying its signed shoulder provenance."""
    path = Path(path)
    if digest(path) != expected_sha256:
        raise ValueError("The archived auxiliary rim file does not match the accepted shoulder")
    data = json.loads(path.read_text())
    native, original = provider()
    spec = RegularDiskMetric.read(CAP / "regular_cap_config.json", METRIC)
    prefix = native["linearSlope"]
    static = {**native["parameters"], "modes": list(range(2, 97, 2)),
              "original_sha256": digest(original), "regular_disk_sha256": spec.sha256}
    auxiliary = {"D", "independent_low_mode_absolute_difference"}
    if set(data) != set(static) | auxiliary or any(data[k] != v for k, v in static.items() if k not in auxiliary):
        raise ValueError("The recovered source port or radial metric identity differs")
    slopes = data["D"]
    if not (len(prefix) == 24 and len(slopes) == 48 and slopes[:24] == prefix
            and all(math.isfinite(v) and v > 0 for v in slopes)
            and math.isfinite(data["independent_low_mode_absolute_difference"])
            and data["independent_low_mode_absolute_difference"] >= 0):
        raise ValueError("Incomplete stored physical Fourier port")
    bind(path, data, native)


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
    bind(path, data, native)
