"""Simultaneous cap positions and shapes of two moving true cylinder ports."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial import Chebyshev

def module(name):
    comp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=importlib.util.module_from_spec(comp);comp.loader.exec_module(out);return out

M=module('3f95_short_capsule_nonround_positions')


class Curves:
    def __init__(self,body):
        raw=body.body.planar;self.knots=raw.knots;self.a=body.body.width
        T=lambda n:Chebyshev.basis(n).convert(kind=Poly)
        # All shape functions are odd under a half-turn, hence the total material length is exact.
        cols=[]
        for p in raw.data:
            f=Poly(p);x=T(1)
            cols.append([f,x,T(3)-x,T(5)-x,f-x,f*T(2),f*T(4)])
        deg=max(p.degree() for col in cols for p in col)
        self.poly=np.zeros((3,len(cols),len(cols[0]),deg+1))
        for j,row in enumerate(cols):
            for k,p in enumerate(row):
                for d in range(3):
                    a=p.deriv(d).coef
                    self.poly[d,j,k,:len(a)]=a
        self.pr=np.zeros((len(cols),len(cols[0])))
        self.degree=deg
        accum=np.zeros(len(cols[0]))
        for j,l in enumerate(self.knots[:-1]):
            self.pr[j]=accum-self.prim(l)@self.poly[0,j].T
            accum=self.pr[j]+self.prim(self.knots[j+1])@self.poly[0,j].T
        if abs(accum).max()>2e-12:raise ArithmeticError('Support functions do not close')
    def prim(self,th):
        out=[th,np.sin(th)];x=np.cos(th);ss=np.sin(th)
        for k in range(2,self.degree+1):out.append((ss*x**(k-1)+(k-1)*out[k-2])/k)
        return np.stack(out,axis=-1)
    def trace(self,u,p,q):
        o=self.knots[0];th=o+u.copy();ck=np.einsum('djkn,k->djn',self.poly,p)
        # The lower integration limit has x=0. Every glue function except x,T3-x,T5-x has a flat germ.
        x0=np.cos(o);powers=x0**np.arange(self.degree+1)
        fp0=-np.sin(o)*float(ck[1,0]@powers)
        for _ in range(18):
            j=np.clip(np.searchsorted(self.knots,th,side='right')-1,0,len(self.knots)-2)
            x=np.cos(th);si=np.sin(th);pw=x[:,None]**np.arange(self.degree+1)
            hh,hx,hxx=(np.sum(ck[d,j]*pw,axis=1) for d in range(3))
            fp=-si*hx;rad=1+q+hh-x*hx+(1-x*x)*hxx
            if rad.min()<.045:raise ValueError('A proposed actual port is not regular')
            B=self.pr[j]@p+np.sum(self.prim(th)*ck[0,j],axis=1)+fp-fp0
            dx=((1+q)*(th-o-u)+B)/rad
            if abs(dx).max()<8e-14:break
            th-=dx
        else:raise ValueError('The genuine new port registration failed')
        n=np.stack([x,si,x*0],axis=1);t=np.stack([-si,x,x*0],axis=1)
        P=(1+q+hh)[:,None]*n+fp[:,None]*t+np.array([0,0,.3])
        return np.stack([P,(1+q)*t,-(1+q)**2*n/rad[:,None]])
    def pair(self,u,phase,p):
        # At both x-axis support points the variable outer modes vanish exactly.
        # The negative x support thus increases by 0.15*phase.
        o=np.array([.15,-.15*phase,p[0],p[1],p[2],0,0])
        i=np.array([.15+p[3],0,0,0,0,p[4],p[5]])
        return np.stack([self.trace(u,o,self.a),self.trace(u,i,-self.a)])


class Moving(M.Sample):
    def __init__(self,body,ports,phase,ns,nu,n,m,offset):
        super().__init__(body,0,ns,nu,n,m,offset)
        self.zero=self.base;self.ports=ports;self.phase=phase;self.unit=ports.pair(self.u,0,np.zeros(6))
        s=self.s
        H=s**3*(10-15*s+6*s*s);dH=30*s*s*(1-s)**2;ddH=60*s*(1-s)*(1-2*s)
        self.H=np.stack([np.stack([1-H,-dH,-ddH]),np.stack([H,dH,ddH])])
    def put(self,p):
        dep=self.ports.pair(self.u,self.phase,p)-self.unit
        grid=[]
        for orig,(a,b) in zip(self.zero,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)],strict=True):
            grid.append(orig+np.einsum('js,jui->sui',self.H[:,a],dep[:,b]).reshape(-1,3))
        self.base=grid
    def measure(self,c,p,jac=False):
        self.put(p)
        return self.info(c,jac)
    def deriv(self,c,p):
        ref=self.measure(c,p,True)
        jr=[];kr=[]
        # Only six true shape columns are differenced. The position and curvature constraints
        # are re-evaluated nonlinearly on every accepted field and every independent lattice.
        for j in range(6):
            dx=np.zeros(6);dx[j]=1e-6
            self.put(p+dx);up=self.info(c,True)
            self.put(p-dx);dn=self.info(c,True)
            jr.append((up[1]-dn[1])/(2e-6));kr.append((up[3]-dn[3])/(2e-6))
        self.put(p)
        return ref[0],ref[1],np.concatenate([ref[2],np.stack(jr,axis=-1)],axis=-1),ref[3],np.concatenate([ref[4],np.stack(kr,axis=-1)],axis=-1),ref[5]


def run(opt):
    body=M.source.UpperShoulder();ports=Curves(body)
    prev=None;old=0;records=[];opt.out.mkdir(parents=True,exist_ok=True)
    for phase in opt.phases:
        def sel(ns,nu,off):return Moving(body,ports,phase,ns,nu,opt.n,opt.m,off)
        t=sel(2*opt.n,4*opt.m+3,.5);v=sel(4*opt.n+1,8*opt.m+9,.239);w=sel(6*opt.n+1,10*opt.m+11,.7369)
        c=np.zeros((t.knum,3));p=np.array([0.,0.,-.15*phase,-.15*phase,0.,0.])
        # The first outer guess is the original profile change exactly: -.15*x-.15*(f-x)=-.15 f.
        start=w.measure(c,p)
        if prev is not None:
            xx,pp=prev;trial_c=xx*phase/old;trial_p=pp*phase/old
            try:
                trial=w.measure(trial_c,trial_p)
                if trial['K']<=max(opt.K,start['K']) and trial['peak']<start['peak']:c,p=trial_c,trial_p
            except ValueError:pass
        base=w.measure(c,p);results=[]
        B=t.b;Rpos=np.kron(B[3].T@B[3]+2*B[4].T@B[4]+B[5].T@B[5],np.eye(3))
        n=c.size;R=np.zeros((n+6,n+6));R[:n,:n]=Rpos;R[n:,n:]=np.eye(6)*12
        for it in range(opt.steps):
            tr,res,J,K,C,peak=t.deriv(c,p);vr=v.measure(c,p);wr=w.measure(c,p)
            peak0=max(tr['peak'],vr['peak'],wr['peak']);K0=max(tr['K'],vr['K'],wr['K'])
            bad0=max(0.,K0-opt.K);wgt=1+24*(peak/max(peak.max(),1e-30))**4
            A=(J*np.sqrt(wgt[:,None,None])).reshape(-1,n+6);y=(res*np.sqrt(wgt[:,None])).ravel()
            G=np.vstack([C.reshape(-1,n+6),-C.reshape(-1,n+6),np.c_[np.zeros((6,n)),np.eye(6)],np.c_[np.zeros((6,n)),-np.eye(6)]])
            kb=np.r_[K.ravel(),-K.ravel()];budget=np.r_[np.minimum(.45,np.maximum(opt.K-.016-kb,-.25)),np.full(12,.045)]
            best=None
            for reg in (.003,.016,.055):
                H=A.T@A+reg**2*R+np.eye(n+6)*5e-5;gradient=A.T@y+reg**2*R@np.r_[c.ravel(),p]
                d,active,err=M.cut_direction(H,gradient,G,budget)
                for scl in (1.,.65,.4,.25,.125,.0625,.03125):
                    cc=c+scl*d[:n].reshape(c.shape);pp=p+scl*d[n:]
                    try:
                        obs=[g.measure(cc,pp) for g in (t,v,w)]
                    except ValueError:continue
                    pk=max(z['peak'] for z in obs);ku=max(z['K'] for z in obs)
                    if bad0:
                        acceptable=ku<K0-.0001 and pk<peak0+.15*(K0-ku)
                    else:acceptable=ku<=opt.K and all(o['peak']<x['peak'] for o,x in zip(obs,(tr,vr,wr),strict=True))
                    if acceptable:
                        score=pk+2*max(0.,ku-opt.K)
                        if best is None or score<best[0]:best=score,cc,pp,dict(**obs[-1],max_three=pk,K_three=ku,scale=scl,reg=reg,active=active)
                if best:break
            if best is None:break
            _,c,p,row=best;results.append(row)
        end=[g.measure(c,p) for g in (t,v,w)]
        raw=ports.pair(w.u,phase,p)
        # This end test compares all true jets, including the two noncircular material parallels.
        field=w.fields(c)
        seam=0
        for j,(i,side) in enumerate([(0,0),(-1,1)]):
            jj=np.arange(len(w.u))+(len(w.s)-1)*len(w.u)*side
            exact=[raw[j,0],np.broadcast_to([0,0,1-2*side],(len(jj),3)),raw[j,1],np.zeros((len(jj),3)),np.zeros((len(jj),3)),raw[j,2]]
            seam=max(seam,max(np.max(abs(f[jj]-g)) for f,g in zip(field,exact,strict=True)))
        row=dict(phase=phase,start=start,seed=base,end=end[-1],max_three=max(z['peak'] for z in end),K_three=max(z['K'] for z in end),
                 accepted=len(results),seam=float(seam),physical=p.tolist(),coefficient=M.basis.array_sha(c),history=results)
        print(json.dumps({k:v for k,v in row.items() if k!='history'}),flush=True)
        records.append(row);prev=c,p;old=phase
        np.savez(opt.out/f'phase-{phase}.npz',c=c,p=p,phase=phase)
    (opt.out/'actual.json').write_text(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),g='original exact nonround tau=1 capsule',cases=records)))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=7);ap.add_argument('--m',type=int,default=4)
    ap.add_argument('--steps',type=int,default=9);ap.add_argument('--phases',type=float,nargs='+',default=[.125,.25,.5,.75,1.])
    ap.add_argument('--K',type=float,default=3.407);ap.add_argument('--out',type=Path,required=True)
    run(ap.parse_args())
