"""Solve the staged negative turn against two independently fixed W=.30 nonlinear disks."""
import argparse
from functools import partial
from pathlib import Path
import sys

from regular_joint import CAP
from regular_cap_factory import FIXED_R052_W030,FIXED_W030
from plateau_profile import PlateauTurns
from steep_joint import disk_port,run,step

DISKS={"r052":FIXED_R052_W030,"r0295":FIXED_W030}
SOURCE=Path(__file__).with_name("plateau_profile.py")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","out"):p.add_argument("--"+name,type=Path,required=True)
    for name in ("restart","freeze"):p.add_argument("--"+name,type=Path)
    p.add_argument("--variant",required=True,choices=tuple(DISKS))
    p.add_argument("--q",type=float);p.add_argument("--modes",type=int);p.add_argument("--lam",type=float)
    p.add_argument("--tol",type=float,default=4e-6);a=p.parse_args();disk=DISKS[a.variant]
    if (disk.radius,disk.slope)!=(.52 if a.variant=="r052" else .295,.30):
        raise ValueError("The selected shoulder did not receive its physical disk")
    try:
        if a.lam is None:run(a,disk=disk,entry=__file__)
        else:step(a,disk=disk,port_provider=partial(disk_port,disk),profile=PlateauTurns,
                  control=(2.7,2.35),profile_source=SOURCE)
    except (AttributeError,IndexError,KeyError,TypeError,ImportError):
        import traceback
        traceback.print_exc();sys.exit(22)
