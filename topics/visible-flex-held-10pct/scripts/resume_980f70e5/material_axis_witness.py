"""Lower-bound the true physical Gram error at an actual integer shoulder node on its first material axis."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from true_profile import TrueTurns,v,low,high
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('shoulder','fixed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--index',type=int,required=True);a=p.parse_args();i=a.index
    read=lambda x:json.loads(x.read_bytes());src=read(a.shoulder.with_suffix('.json'))
    assert src['arrays']==sha(a.shoulder) and src['fixed_target']==sha(a.fixed)
    with np.load(a.shoulder) as z:
        s=F(z['knots'][i]);end=F(z['physical_end'].item());assert F(z['lift_width'].item())<s<=end
        t=max(F(0),min(F(1),4*s/end-3))
        e=F(z['chart_warp'].item())*(1-t**3*(10-15*t+6*t*t))
        row=z['jets'][:,:,i];odd=z['odd'];n=len(odd)
        vx=sum(map(F,row[1,:n]));vz=sum(map(F,row[1,2*n:]));ty=sum(F(y)*int(k) for y,k in zip(row[0,n:2*n],odd))
        phy=TrueTurns(read(a.fixed),z);r=phy.jets(v(s))[0];hp=phy.coordinate(v(s))[1]
    ev=[abs(v(vx**2+vz**2)/hp**2-1),abs(v(ty**2)/(r*v(1-e))**2-1)]
    interval=[math.nextafter(float(max(map(low,ev))),-math.inf),math.nextafter(float(max(map(high,ev))),math.inf)]
    out=dict(source=sha(Path(__file__)),shoulder=sha(a.shoulder),fixed=sha(a.fixed),metric=src['metric'],index=i,s=str(s),theta=0,actual_axis_Gram_norm=interval)
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
