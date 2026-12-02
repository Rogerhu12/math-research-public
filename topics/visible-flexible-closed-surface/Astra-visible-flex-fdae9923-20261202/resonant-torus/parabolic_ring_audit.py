"""Full-domain independent nonlinear screen, including both sides of every detected transition."""
from pathlib import Path
import sys,json,argparse
import numpy as np
from meridian_piecewise_evaluator import activate
activate()
from released_field_provider import ReleasedField
from parabolic_field_provider import ParabolicField
from parabolic_ring_fit import states

def audit(source,opt,archive,record,ny,nu,roots,child=None):
    sys.path.insert(0,str(opt))
    from window_fixed_fit import FixedReference,WindowField
    from reference_audit import radial_metric
    fr=WindowField(source);ref=FixedReference(fr,768)
    base=ReleasedField(fr,np.load(archive),'n:.88/.966/.015')
    actual=ParabolicField(base,record)
    if child:
        from parabolic_child_provider import ParabolicChild
        actual=ParabolicChild(actual,child)
    r=np.array(roots)
    delta=np.r_[0.,np.logspace(-8,-3,9),-np.logspace(-8,-3,9)]
    y=np.unique(np.r_[0.,.4,.5,1.,(np.arange(ny)+.751)/ny,(r[:,None]+delta).ravel()])
    u=2*np.pi*(np.arange(nu)+.623)/(3*nu)
    rows=[]
    for yy in np.array_split(y,max(1,len(y)//8)):
        _,e,g,uu,t=ref.evaluate(yy,u)
        Kg=radial_metric(fr.jets(yy,ref.u),True)[0][5][:,0]
        S,norm,km,_=states(actual.jets(yy,u),e,g,uu,t)
        K=S[11];A,B,C=S[8:11];II=(A-2*B*t+C*t*t)/e
        for i,v in enumerate(yy):
            rows.append((v,Kg[i],K[i].min(),K[i].max(),II[i].min(),II[i].max(),norm[i].max(),km[i].max()))
    a=np.array(rows);pos=a[:,1]>1e-8;bad=pos&(a[:,2]<-1e-8);mixed=pos&(a[:,4]<-1e-8)&(a[:,5]>1e-8)
    print(json.dumps(dict(ny=ny,nu=nu,positive_rings=int(pos.sum()),negative_on_positive=int(bad.sum()),
            mixed_IIyy=int(mixed.sum()),bad_rows=[list(row) for row in a[bad][:15]],peak=float(a[:,6].max()),
            peak_y=float(a[a[:,6].argmax(),0]),curvature=float(a[:,7].max()),min_K_positive=float(a[pos,2].min()),
            transition_rows=[list(a[np.argmin(abs(a[:,0]-v))]) for v in roots])),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ny',default=1001,type=int);p.add_argument('--nu',default=256,type=int)
    p.add_argument('--record',type=Path);p.add_argument('--child',type=Path);a=p.parse_args()
    source=Path(__file__).resolve().parent;opt=source.parent/'resonant-nonlinear-work'
    audit(source,opt,opt/'window-fixed01-4.npz',a.record or source/'parabolic-ring-fields.json',
        a.ny,a.nu,json.loads((source/'target-curvature-roots.json').read_text()),a.child)
