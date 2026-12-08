#!/usr/bin/env python3
"""Certify the central values for the explicit conductor-five quadratic character.

Run with PARI/GP. The primitive AFE and interval arithmetic are shared with
the sixteen-curve packet. The original curve equations and the two physical
orientations are kept in the output.
"""
import ast
import hashlib
from pathlib import Path
import subprocess

from certify_fixed_sixteen_cubic_packet import central_interval, enclose_text

CURVES = (28125, 3125, -225000, -25000)

GP = """
run(d) = {
  my(E=ellinit([0,d]), N=ellglobalred(E)[1], w=ellrootno(E));
  print("DATA|",d,"|",N,"|",w);
  if(w==1,print("COEFF|",d,"|",ellan(E,8*(sqrtint(N)+1))));
};
for(k=1,#ds,run(ds[k]));
print("END");
"""


def main():
    run = subprocess.run(
        ["gp", "-f", "-q", "-s", "256M"],
        text=True,
        input="ds=" + str(list(CURVES)) + ";\n" + GP,
        capture_output=True,
        check=True,
    )
    if run.stderr.strip() or not run.stdout.rstrip().endswith("END"):
        raise RuntimeError(run.stderr or "incomplete output from PARI")
    rows = {}
    coefficients = {}
    for line in run.stdout.splitlines():
        fields = line.split("|")
        if fields[0] == "DATA":
            _, d, conductor, sign = fields
            rows[int(d)] = int(conductor), int(sign)
        if fields[0] == "COEFF":
            _, d, values = fields
            coefficients[int(d)] = ast.literal_eval(values)
    assert set(rows) == set(CURVES)
    for d in CURVES:
        conductor, sign = rows[d]
        print(f"d={d} conductor={conductor} sign={sign}")
        if sign == -1:
            print("  L(1)=0 by the functional equation")
        else:
            assert sign == 1
            an = coefficients[d]
            enclosure = central_interval(conductor, an)
            digest = hashlib.sha256(",".join(map(str, an)).encode()).hexdigest()
            print(f"  {len(an)} exact coefficients SHA256 {digest}")
            print("  L(1) with both tails:", enclose_text(enclosure))
            print("  positive:", enclosure[0] > 0)
            if d in (28125, 3125):
                assert enclosure[0] > 0
    print("source SHA256", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
