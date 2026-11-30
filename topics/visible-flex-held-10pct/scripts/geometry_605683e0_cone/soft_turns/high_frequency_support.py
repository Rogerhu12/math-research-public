"""Continue in true support only after an actual native one-frequency refinement with all physical controls fixed."""
import argparse
from pathlib import Path
import subprocess
import sys


def main(a):
    a.out.mkdir(parents=True,exist_ok=False);source=Path(__file__).parent
    subprocess.run([sys.executable,"-u",source/"native_one_frequency.py","--seed",a.seed,"--source",a.source,
                    "--design-interior","--tol","4e-6","--out",a.out/"frequency"],check=True)
    next_field=a.out/"frequency"/"original-return"
    subprocess.run([sys.executable,"-u",source/"free_gap_protection.py","--source",a.source,
                    "--initial",next_field,"--out",a.out/"branch"],check=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    main(p.parse_args())
