"""Evaluate the same forced velocity problem with uniform partial-panel meridian integrals."""
import argparse
from pathlib import Path
from accurate_shell import AccurateShell
from initial_velocity import run

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--parent',type=Path,required=True);a.add_argument('--order',type=int,default=768)
    a.add_argument('--spans',type=int,default=48);a.add_argument('--modes',type=int,default=8);a.add_argument('--output',type=Path,default='velocity48-corrected.npz')
    a.add_argument('--initial',type=Path);a.add_argument('--iterations',type=int,default=100);a.add_argument('--passes',type=int,default=3)
    a.add_argument('--ridge',type=float,default=.003);run(a.parse_args(),AccurateShell)
