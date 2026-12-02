"""Read the closed-form physical tensor and its two jets on a refinement grid for fixed-metric correction."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha
from physical_center_jet import lift
from readback_closed_step import eval_field,coeff_field,sample_grid,geometry,update
from smallcut_c2_representative import SharedJetQuintic
from true_profile import TrueTurns,v as exact


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('tensor','fixed','out'):p.add_argument('--'+x,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=32);p.add_argument('--radial-sub',type=int,default=1);p.add_argument('--offset',type=float,default=0.)
    a=p.parse_args();receipt=read(a.tensor.with_suffix('.json'));assert sha(a.tensor)==receipt['arrays'] and sha(a.fixed)==receipt['fixed_target']
    with np.load(a.tensor) as z:
        k=z['knots'];odd=z['odd'];even=z['even'];c=z['core_coefficients'];m=z['core_frequencies'];e=z['chart_E0'].item();width=z['lift_width'].item();assert z['chart_Epp']==0 and e==z['chart_warp']
        rep=SharedJetQuintic(k,z['jets']);model=TrueTurns(read(a.fixed),z)
    s=sample_grid(k,a.radial_sub);nt=a.quarter;t=np.unique(np.r_[0.,(np.arange(nt)+a.offset)*np.pi/(2*nt),np.pi/2])
    order=[('source_position',0,0),('source_s',1,0),('source_theta',0,1),('source_ss',2,0),('source_st',1,1),('source_tt',0,2)]
    fn=lambda rad,i,j:eval_field(rep,rad,i,t,odd,even,False,j)
    X={(i,j):fn(s,i,j) for _,i,j in order}
    lift(s,width,X,lambda i,j:fn(s[:1],i,j)[:,0],m,c,e,t)
    r=np.array([float(model.jets(exact(x))[0].mid) for x in s]);hp=np.array([float(model.coordinate(exact(x))[1].mid) for x in s])
    u=np.clip(4*s/k[-1]-3,0,1);ee=e*(1-u**3*(10-15*u+6*u*u));ep=-120*e*u**2*(1-u)**2/k[-1]
    us=-.5*np.outer(np.sin(2*t),ep);ut=1-np.outer(np.cos(2*t),ee)
    g=(hp**2+r**2*us**2,r**2*us*ut,r**2*ut**2);acc={}
    update(acc,geometry(X[1,0],X[0,1],X[2,0],X[1,1],X[0,2],X[0,0],g),s,t)
    for kw in ('support','area'):acc[kw][0]*=-1
    packet={kw:X[i,j] for kw,i,j in order};packet.update(knots=s,theta=t,target_Gram=np.stack(g,-1),quadrant_only=True)
    raw=a.out.with_suffix('.npz');np.savez_compressed(raw,**packet)
    result=dict(source=sha(Path(__file__)),arrays=sha(raw),tensor=sha(a.tensor),fixed_target=sha(a.fixed),field=receipt.get('field'),grid_covers='closed material quadrant with exact reflection',mesh=[len(t),len(s)],angle_offset=a.offset,quantities=acc)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(acc)


if __name__=='__main__':main()
