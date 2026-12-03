"""Evaluate the delivered bf5e macro core at one exact interior material point."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile


SOURCE = "topics/visible-flex-held-10pct/scripts/resume_980f70e5/"
CONTROL = ("parameters/common-lobatto48-raw128-r64-full/"
           "keep-shared-cap/joint-full72-axis-return-cap.json")
SOURCES = {
    "keep_macro_variable_anisotropy.cjs":
        "b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e",
    "keep_extended_taylor_port.cjs":
        "c793cf9311d738efca7271a7e45b90641f880999881025f4e60c7c1b314151ad",
    CONTROL: "a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89",
}

TRACE = """
const {Q} = require('./keep_macro_variable_anisotropy.cjs');
const {exactCartesianTrace} = require('./keep_extended_taylor_port.cjs');
const words = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const result = exactCartesianTrace(words, new Q(1n, 200n), 0);
process.stdout.write(JSON.stringify(result.jet.map(row => row[0])));
"""


def main():
    repo = Path(__file__).resolve().parents[4]
    with tempfile.TemporaryDirectory() as name:
        work = Path(name)
        for path, digest in SOURCES.items():
            data = subprocess.check_output(["git", "show", "HEAD:" + SOURCE + path],
                                           cwd=repo)
            assert sha256(data).hexdigest() == digest
            if path == CONTROL:
                words = [float.fromhex(s) for s in json.loads(data)["polar_delta_hex"]]
            else:
                (work / path).write_bytes(data)
        rows = json.loads(subprocess.check_output(["node", "-e", TRACE], cwd=work,
                                                  input=json.dumps(words).encode()))
    q = Fraction
    radius = q(1, 200)
    assert radius < q(9, 500) - q(1, 80)
    co, si = q(3, 5), q(4, 5)
    trig = [(q(1), q(0))]
    for _ in range(13):
        c, s = trig[-1]
        trig.append((c*co - s*si, s*co + c*si))
    tangent = []
    for axis, row in enumerate(rows):
        deriv = q(0)
        for i, value in enumerate(row):
            mode = 2*i + int(axis < 2)
            c, s = trig[mode]
            deriv += mode * q(value) * (c if axis == 1 else -s)
        tangent.append(deriv)
    defect = sum(v*v for v in tangent) / radius**2 - 1
    print("signed angular relative defect", float(defect))
    print("exact reduced fraction SHA256", sha256(str(defect).encode()).hexdigest())
    assert q("1.97317e-31") < defect < q("1.97319e-31")


if __name__ == "__main__":
    main()
