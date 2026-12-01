"""Independently evaluate the fixed-annulus child on all six marked R395 charts at actual phase and angle."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('fixed',Path(__file__).with_name('3f95_short_waist_fixed_annulus_complement.py'))
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)


class Actual:
    def __init__(self,base,S,c):
        self.base=base;self.body=base.body;self.S=S;self.c=c

    def six(self,j,x,u,h):
        z=self.base.xjets(j,x,u,h);flip=j<3;k=5-j if flip else j;t=1-x if flip else x
        sel=t<self.base.v0 if k==5 else np.ones(len(x),bool)
        if not sel.any():return z
        v=t[sel];q=self.base.arc.at(k,v);alpha,f,_,_,Ev=F.H.metric(self.body,k,v)
        radial,angles=self.S.factors(q,u-h,2)
        def world(a,b):
            p=np.einsum('rc,ukc->ruk',np.einsum('rnc,nc->rc',radial[a],self.c),angles[b],optimize=True)
            co=np.cos(u);si=np.sin(u)
            return np.stack((p[...,0]*co-p[...,1]*si,p[...,0]*si+p[...,1]*co,(-1 if flip else 1)*p[...,2]),axis=-1)
        V=world(1,0);s=-1 if flip else 1
        change=(world(0,0),s*alpha[:,None,None]*V,world(0,1),alpha[:,None,None]**2*world(2,0)+(Ev/(2*alpha))[:,None,None]*V,
                s*alpha[:,None,None]*world(1,1),world(0,2))
        z[sel]+=np.stack(change,axis=-2)
        return z


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('parent','old','front','child','out'):p.add_argument(name,type=Path)
    p.add_argument('--width',type=float,default=.9);p.add_argument('--decay',type=float,default=.35)
    p.add_argument('--radial',type=int,default=65);p.add_argument('--angular',type=int,default=149);p.add_argument('--phases',type=int,default=5)
    p.add_argument('--jet-widths',type=float,nargs=3,default=[1.,1.,1.])
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c'].copy();key=F.H.C.F.R.sha(co);body=F.H.C.F.Outer(int(f['spans']),co)
    base=F.Closed(body,o.old,o.front,o.width,o.decay,o.jet_widths)
    with np.load(o.child,allow_pickle=False) as f:
        src=(F.digest(o.old),F.digest(o.front),key,o.width,o.decay)
        if tuple(o.jet_widths)!=(1.,1.,1.):src=src+(tuple(o.jet_widths),)
        if str(f['src'])!=str(src):raise ValueError('wrong actual inputs')
        S=F.Shape(base,int(f['spans']),int(f['modes']));c=f['c'].copy()
    actual=Actual(base,S,c);rows=F.W.Whole.observe(actual,o.radial,o.angular,np.linspace(0,np.pi/3,o.phases))
    z=dict(target=key,closed_base=F.digest(o.old),fixed_front=F.digest(o.front),field=F.digest(o.child),coeff=F.H.C.F.R.sha(c),
           whole_observations=dict(gram=max(p['error'] for p in rows),K=max(p['curvature'] for p in rows)),
           worst=max(rows,key=lambda p:p['error']),rows=rows)
    o.out.write_text(json.dumps(z)+'\n');print(json.dumps({k:v for k,v in z.items() if k!='rows'}))
