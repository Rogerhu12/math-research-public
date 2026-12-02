"""Test the new complete field's own full two-dimensional metric and true outer material curve."""
import argparse
from pathlib import Path
import chart_collar_march as S
from third_shell import FullThird,ThirdPairs
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--field',type=Path,required=True);p.add_argument('--stage',type=float,default=1.)
    p.add_argument('--rays',type=int,default=240);p.add_argument('--highest',type=int,default=90);p.add_argument('--divisions',type=int,default=4);p.add_argument('--phases',nargs='+',type=float,default=[1,.5,.25,.75,0]);p.add_argument('--depths',nargs='+',type=float,default=[.19270833333333334,.21875,.2265625,.234375,.2421875,.25,.2578125,.265625,.2734375,.28125,.3,.32,.34,.36,.4,.45,.5]);p.add_argument('--point',type=float,default=.06);p.add_argument('--start',type=float,default=.14);p.add_argument('--full',type=float,default=.215);p.add_argument('--amplitude',type=float,default=0.);p.add_argument('--wave',type=int,default=3);p.add_argument('--offset',type=float,default=0.);p.add_argument('--floor',type=float,default=.0001)
    a=p.parse_args();FullThird.checkpoint=a.field;FullThird.stage=a.stage;S.AccurateShell=FullThird;S.PairedShell=ThirdPairs;S.run(a)
