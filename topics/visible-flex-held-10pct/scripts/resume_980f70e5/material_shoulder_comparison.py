"""Compare a full two-chart fixed-material shape with a rigorous equatorial-side point of its actual predecessor."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from true_profile import TrueTurns,v,low,high


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('old','new','cap','fixed','new-proof','cap-proof','out'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();read=lambda f:json.loads(f.read_bytes())
    oldmeta=read(a.old.with_suffix('.json'));meta=read(a.new.with_suffix('.json'));sh=read(a.new_proof);cap=read(a.cap_proof)
    assert sha(a.old)==oldmeta['arrays'] and sha(a.new)==meta['arrays']==sh['tensor'] and sha(a.cap)==cap['cap']
    assert meta['metric']==cap['metric']==sh['fixed_metric']==oldmeta['metric']
    assert sha(a.fixed)==oldmeta['fixed_target']==meta['fixed_target']
    with np.load(a.old) as z:
        i=406;s=F(z['knots'][i]);warp=F(z['chart_E0'].item())
        assert s==F(2275447129664505,2251799813685248) and F(z['lift_width'].item())<s<3*F(z['physical_end'].item())/4
        J=z['jets'][:,:,i];odd=z['odd'];n=len(odd)
        vx=sum(map(F,J[1,:n]));vz=sum(map(F,J[1,2*n:]))
        ty=sum(F(y)*int(k) for y,k in zip(J[0,n:2*n],odd))
        physical=TrueTurns(read(a.fixed),z);radius=physical.jets(v(s))[0];hp=physical.coordinate(v(s))[1]
        vals=[abs(v(vx*vx+vz*vz)/hp**2-1),abs(v(ty*ty)/(radius*(1-v(warp)))**2-1)]
        oldlo=math.nextafter(float(max(map(low,vals))),-math.inf)
        oldhi=math.nextafter(float(max(map(high,vals))),math.inf)
    with np.load(a.new) as z,np.load(a.cap) as c:
        assert np.array_equal(z['jets'][:,:,-1],c['terminal_shoulder']) and z['radius_jets'][1,0,-1]==c['rs'] and z['radius_jets'][2,0,-1]==0
        assert np.array_equal(z['odd'],c['odd']) and np.array_equal(z['even'],c['even'])
    new_bound=max(sh['full_physical_Gram_upper'],cap['whole_continuous_cap_metric'])
    # The four marks live strictly inside the actual physical zero-slope cuff. On fixed g* they
    # contribute exactly zero there. We also include the original fixed-g tiny graph allowance.
    mark=(F(3326400,10**6)*F(1,32*10**36))**2
    plus=math.nextafter(float(F(new_bound)+mark),math.inf)
    assert plus<oldlo
    ans=dict(source=sha(Path(__file__)),old=sha(a.old),new=sha(a.new),cap=sha(a.cap),fixed=sha(a.fixed),
             metric=meta['metric'],new_shoulder_certificate=sha(a.new_proof),unchanged_cap_certificate=sha(a.cap_proof),
             old_material_witness=dict(index=i,s=str(s),theta=0,interval=[oldlo,oldhi]),exact_common_seam=True,
             whole_new_fixed_g_upper_including_marks=plus,whole_new_fixed_marked_g_upper=new_bound,
             guaranteed_absolute_decrease=math.nextafter(oldlo-plus,-math.inf),factor=math.nextafter(plus/oldlo,math.inf))
    a.out.write_text(json.dumps(ans,indent=2)+'\n');print(ans)
if __name__=='__main__':main()
