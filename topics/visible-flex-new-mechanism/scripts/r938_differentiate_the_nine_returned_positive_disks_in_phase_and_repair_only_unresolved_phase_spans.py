"""Implicit material-phase jets for one already solved fixed Dirichlet family."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
import numpy as np
from scipy.interpolate import BPoly

import r938_refine_a_positive_gnomonic_disk_in_regular_zero_boundary_jacobi_directions as refine

def boundary_jets(q,values):
    i=int(q>.5)
    t=2*q-i;d=values[i+1]-values[i]
    w=t**3*(10+t*(-15+6*t))
    return values[i]+w*d,60*t*t*(1-t)**2*d,240*t*(1-t)*(1-2*t)*d


def background_derivatives(x,y,h):
    c=1/np.sqrt(1+x*x+y*y);z=y*c;d=np.sqrt(1-z*z)
    b=np.sqrt(1-h*h*z*z);bh=-h*z*z/b;bhh=-z*z/b-h*h*z**4/b**3
    a1=(bh/h-b/h**2)/d;a2=(bhh/h-2*bh/h**2+2*b/h**3)/d
    f=h-1/h;fp=1+1/h**2;fpp=-2/h**3
    f1=(fp/b-f*bh/b**2)/d**3
    f2=(fpp/b-2*fp*bh/b**2+f*(2*bh**2/b**3-bhh/b**2))/d**3
    v=x*c;w=y*c;k=-v*w;l=1-w*w
    I=np.stack((1-v*v,k,l),axis=-1);V=np.stack((k*k,k*l,l*l),axis=-1)
    return c[...,None]*(a1[...,None]*I+f1[...,None]*V),c[...,None]*(a2[...,None]*I+f2[...,None]*V)


def cof(H,J):
    return H[...,0]*J[...,2]+H[...,2]*J[...,0]-2*H[...,1]*J[...,1]


class Family:
    def __init__(self,cfg,parent):
        with np.load(parent,allow_pickle=False) as f:
            self.degree=int(f['degree']);self.q=f['q'].copy();self.old=f['coefficients'].copy()
            self.b=f['boundary'].copy();self.m=tuple(f['boundary_modes'].tolist())
            primary=BPoly(f['zero_q_spline'],f['q_breaks'])
            if not np.allclose(primary(self.q),self.old[:,len(self.m):],rtol=0,atol=2e-13):
                raise ValueError('Different frozen phase interpolant')
        if self.degree!=20 or not np.array_equal(self.q,np.arange(9)/8):raise ValueError('Wrong original nine states')
        self.opt=cfg;self.nb=len(self.m);self.state={};self.logs={}
        self.u=SimpleNamespace(S=7/20,r=np.arcsin((21/100)/(7/20)))
        op=self.operator(.5)
        _,self.B,self.target,self.X,self.Y=op.grid(*cfg['jet_work'],.273)
        _,self.Bh,self.th,self.xh,self.yh=op.grid(*cfg['hold'],.413)
        self.new=0
        for q,c in zip(self.q,self.old,strict=True):
            self.prepare(float(q),c,'returned-original')

    def operator(self,q):
        return refine.RefinedDisk(SimpleNamespace(S=self.u.S,r=self.u.r,h=.84+.1*q),self.m,self.degree)

    def prepare(self,q,c,source):
        bd,bd1,bd2=boundary_jets(q,self.b)
        if np.max(abs(c[:self.nb]-bd))>2e-14:raise ValueError('Different Dirichlet data')
        H=refine.background(self.X,self.Y,.84+.1*q)
        H+=np.einsum('...kj,k->...j',self.B,c)
        Hb1,Hb2=background_derivatives(self.X,self.Y,.84+.1*q)
        dh=.1;Z=self.B[...,self.nb:,:]
        H1=dh*Hb1+np.einsum('...kj,k->...j',self.B[...,:self.nb,:],bd1)
        J=cof(H[...,None,:],Z)/self.target[...,None];J=J.reshape(-1,J.shape[-1])
        scale=np.maximum(np.linalg.norm(J,axis=0),1e-17)
        def solve(rhs):return np.linalg.lstsq(J/scale,-rhs.ravel(),rcond=2e-13)[0]/scale
        c1=solve(cof(H,H1)/self.target)
        H1+=np.einsum('...kj,k->...j',Z,c1)
        H2=dh**2*Hb2+np.einsum('...kj,k->...j',self.B[...,:self.nb,:],bd2)
        rhs2=(cof(H,H2)+2*(H1[...,0]*H1[...,2]-H1[...,1]**2))/self.target
        c2=solve(rhs2)
        self.state[q]=np.array([c[self.nb:],c1,c2])
        self.logs[q]=dict(source=source,e_prime=float(np.max(abs(cof(H,H1)/self.target))),
                           e_second=float(np.max(abs(rhs2.ravel()+J@c2))))

    def polynomial(self):
        knots=sorted(self.state)
        return BPoly.from_derivatives(knots,[self.state[q] for q in knots]),knots

    def observe(self,q,coeff):
        c=np.r_[boundary_jets(q,self.b)[0],coeff]
        H=refine.background(self.xh,self.yh,.84+.1*q)+np.einsum('...kj,k->...j',self.Bh,c)
        a,b,d=np.moveaxis(H,-1,0)
        e=(a*d-b*b)/self.th-1
        i=np.unravel_index(np.argmax(abs(e)),e.shape)
        return dict(phase=float(q),relative_det=float(abs(e[i])),signed_det_defect=float(e[i]),
                    xy=[float(self.xh[i]),float(self.yh[i])],
                    minimum_hessian=float(np.min((a+d-np.hypot(a-d,2*b))/2)))

    def check(self,frac):
        pp,knot=self.polynomial();reports=[];bad=[]
        for l,r in zip(knot[:-1],knot[1:],strict=True):
            obs=[self.observe(l+(r-l)*a,pp(l+(r-l)*a)) for a in frac]
            worst=max(obs,key=lambda z:z['relative_det'])
            reports.append(dict(span=[l,r],worst=worst,least=min(v['minimum_hessian'] for v in obs)))
            if worst['relative_det']>self.opt['trigger'] or reports[-1]['least']<=0:bad.append(((l+r)/2,worst['relative_det']))
        return reports,sorted(bad,key=lambda t:-t[1])

    def add_new(self,q):
        if q in self.state:raise ValueError('Cannot repeat a paid parameter station')
        op=self.operator(q);history=op.fit(boundary_jets(q,self.b)[0],self.opt['new_spatial_work'])
        self.prepare(q,op.c,'new-unresolved-span');self.logs[q]['new_spatial_history']=history;self.new+=1

    def snapshot(self,path):
        pp,ks=self.polynomial();np.savez_compressed(path,q=np.asarray(ks),shared_jet=np.array([self.state[k] for k in ks]),
             boundary=self.b,boundary_modes=np.array(self.m),degree=self.degree,bernstein=pp.c)


def main():
    ap=argparse.ArgumentParser()
    for n in ('config','inputs','out'):ap.add_argument('--'+n,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_text());opt=cfg['parameter'];o.out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_spatial_solves=0,old_bridge_solves=0,stages=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        fp=o.out/'summary.tmp';fp.write_text(json.dumps(doc,allow_nan=False)+'\n');fp.replace(o.out/'summary.json')
    save()
    try:
        fam=Family(opt,o.inputs/'degree-20-continuous-phase-Dirichlet-family.npz')
        fractions=opt['test_fractions']
        for stage in range(opt['max_levels']+1):
            fam.snapshot(o.out/f'phase-family-after-{stage}.npz')
            rows,bad=fam.check(fractions)
            doc['stages'].append(dict(level=stage,stations=len(fam.state),unresolved=len(bad),
                  max_test=max(v['worst']['relative_det'] for v in rows),cells=rows))
            doc['source_jet_reports']=fam.logs;doc['new_stations']=fam.new;save()
            if stage==opt['max_levels'] or not bad or fam.new>=opt['max_new_stations']:break
            for q,_ in bad[:opt['max_new_stations']-fam.new]:
                fam.add_new(q);fam.snapshot(o.out/'latest-completed-station.npz')
        # A second shifted set sees every final span, even ones already below trigger.
        doc['independent_phase_spans'],_=fam.check(opt['independent_fractions'])
        fam.snapshot(o.out/'complete-shared-q-jets-for-continuum-enclosure.npz')
        doc['new_stations']=fam.new;doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
