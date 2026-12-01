"""Extend a real fitted twofold shoulder into its own curved native outer wall."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BPoly, CubicHermiteSpline
from scipy.integrate import solve_ivp


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C=load('3f95_strong_waist_twofold_outer_cauchy')
G=load('3f95_strong_fitted_twofold_compensated_cauchy')
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Arc:
    def __init__(self,waist,upper,vend,panels):
        self.waist,self.upper=waist,upper
        v=np.unique(np.r_[np.linspace(0,vend,panels+1),np.clip(waist.m.width,0,vend)])
        nodes,weights=np.polynomial.legendre.leggauss(8)
        widths=np.diff(v)
        # Bound the number of actual world Fourier rows kept alive at once.
        lengths=[]
        for chunk in np.array_split(np.arange(len(widths)),int(np.ceil(len(widths)/10))):
            x=v[chunk,None]+widths[chunk,None]*(nodes[None,:]+1)/2
            h=self.values(x.ravel())[0].reshape(x.shape)
            lengths.extend(widths[chunk]*(h@weights)/2)
        ss=np.r_[0.,np.cumsum(lengths)]
        h,f,fs,kg=self.values(v)
        self.s=CubicHermiteSpline(v,ss,h)
        self.inverse=CubicHermiteSpline(ss,v,1/h)
        self.profile=BPoly.from_derivatives(ss,np.column_stack((f,fs,-kg*f)))
        self.stop=float(ss[-1]);self.vend=vend
        z=v[:-1]+.317*widths;hz,fz,sz,kz=self.values(z)
        numeric=self.parts(self.s(z))
        self.table_error=[float(np.max(abs(a-b))) for a,b in zip((fz,sz,kz),numeric)]
    def values(self,v):
        x=1-v if self.upper else v
        metric,gamma,K=self.waist.geometry(0 if self.upper else 5,x,np.array([.127]))
        h=np.sqrt(metric[:,0,0,0])
        f=np.sqrt(metric[:,0,1,1])
        fs=(-1 if self.upper else 1)*gamma[:,0,1,1]*f/h
        return h,f,fs,K[:,0]
    def parts(self,s):
        s=np.clip(s,0.,self.stop)
        f=self.profile(s)
        return f,self.profile(s,1),-self.profile(s,2)/f


class Inlet(C.M.Inlet):
    def __init__(self,waist,upper,field):
        self.model=G.D2
        self.shoulder=G.D2.Shoulder(field)
        self.archive=sha(field)
        self.end=self.shoulder.radii[-1]
        x=0. if upper else 1.
        metric,gamma,_=waist.geometry(1 if upper else 4,np.array([x]),np.array([.127]))
        rate=waist.m.flat*(-1. if upper else 1.)
        self.h=np.sqrt(metric[0,0,0,0])/abs(rate)
        self.hr=self.h*gamma[0,0,0,0]/rate


class Field(C.M.OuterField):
    def __init__(self,path,inlet,metric):
        self.inlet=inlet
        with np.load(path,allow_pickle=False) as f:
            if str(f['shoulder'])!=inlet.archive or str(f['metric'])!=metric:
                raise ValueError('Different inlet or prescribed material metric')
            self.nodes,self.coeff=f['tau'],f['coeff']
            self.front=C.M.Front(float(f['length']),0.,0.)
            if np.any(self.coeff[0]) or not np.all(np.diff(self.nodes)>0):
                raise ValueError('Invalid two-jet clamping or unordered radial pieces')
        self.k=np.arange(self.coeff.shape[2])


def sample(path,inlet,arc,metric,angles):
    field=Field(path,inlet,metric)
    u=2*np.pi*(np.arange(angles)+.391)/angles
    stencil=field.stencil(u)
    ss=field.nodes
    grid=np.unique(np.r_[ss,ss[:-1]+np.diff(ss)*.2113248654,ss[:-1]+np.diff(ss)*.7886751346])
    v=arc.inverse(grid)
    h,radius,fs,K=arc.values(v)
    envelopes=[]
    for si,vi,f,kg in zip(grid,v,radius,K):
        p=field.jets(si,u,stencil)
        V,U=p[1],p[2]/f
        a,b,c=C.dot(V,V)-1,C.dot(V,U),C.dot(U,U)-1
        err=(abs(a+c)+np.hypot(a-c,2*b))/2
        k=np.max(C.principal(p))
        n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        g=np.stack((C.dot(p[1],p[1]),C.dot(p[1],p[2]),C.dot(p[1],p[2]),C.dot(p[2],p[2])),axis=1).reshape(-1,2,2)
        t=np.stack((C.dot(n,p[3]),C.dot(n,p[4]),C.dot(n,p[4]),C.dot(n,p[5])),axis=1).reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(g))
        eig=np.linalg.eigvalsh(inv@t@inv.swapaxes(-2,-1))
        envelopes.append([float(vi),float(np.max(err)),float(k),float(kg),float(np.min(eig[:,0]))])
    out=np.array(envelopes)
    table=[]
    # Every prefix includes the entry and both independent points per Hermite cell.
    for end in np.unique(np.r_[np.minimum(out[-1,0],[.002,.005,.01,.02,.04,.08,.12]),out[-1,0]]):
        q=out[out[:,0]<=end+1e-13]
        if not len(q):continue
        pos=q[:,3]>1e-10
        table.append(dict(v=float(q[-1,0]),gram=float(max(q[:,1])),curvature=float(max(q[:,2])),
                          positive_K_oriented_root=float(min(q[pos,4])) if any(pos) else None))
    return dict(prefixes=table,actual_sites=[len(grid),angles],seam=float(np.max(abs(field.jets(0.,u,stencil)-C.M.reference(inlet.table(u),*field.front.jets(0.,u))))))


def run(a):
    row=json.loads((a.shoulder/'physical.json').read_text())
    waist=G.G.M.M.J.Waist(reference=a.reference)
    field=a.shoulder/f"compensated-m{row['advance']['mode']}.npz"
    if row['entry']!='twofold' or row['target']!=waist.metric_id or row['archive']!=sha(field) or row['reference']!=sha(a.reference):
        raise ValueError('Native metric or real inlet mismatch')
    arc=Arc(waist,row['upper'],a.vend,a.panels)
    inlet=Inlet(waist,row['upper'],field)
    front=C.M.Front(arc.stop,0.,0.)
    m=C.Evolution(arc,inlet,front,a.mode,a.angles)
    tau=np.linspace(0,arc.stop,a.cells+1)
    def stop(t,y):
        return m.min_curvature(t,y)-.002
    stop.terminal=True;stop.direction=-1
    sol=solve_ivp(m.ode,(0,arc.stop),m.Y0.ravel(),method='DOP853',t_eval=tau,events=stop,
        rtol=2e-10,atol=1e-12,max_step=min(a.max_step,arc.stop/60))
    st=list(sol.t);ys=list(sol.y.T.reshape(len(st),m.n,11))
    if len(sol.t_events[0]) and sol.t_events[0][0]>st[-1]+1e-14:
        st.append(float(sol.t_events[0][0]));ys.append(sol.y_events[0][0].reshape(m.n,11))
    if len(st)<2:raise ArithmeticError(('No adjacent computed Cauchy section',sol.message))
    coeff=[]
    for t,y in zip(st,ys):
        base=C.M.reference(m.table,*front.jets(t,m.u))
        vals=np.stack((y[:,2:5]-base[0],y[:,5:8]-base[1],m.derivatives(t,y)[:,5:8]-base[3]))
        co=np.fft.rfft(vals,axis=1)[:,:m.mode+1]/m.n
        if t==0:
            raw=float(np.max(abs(vals)))
            co[:]=0.
        coeff.append(co)
    np.savez_compressed(a.out,tau=np.array(st),coeff=np.array(coeff),length=front.length,metric=waist.metric_id,
        shoulder=inlet.archive,side='upper' if row['upper'] else 'lower',arc_panels=a.panels,requested_v=a.vend,source=sha(__file__))
    result=sample(a.out,inlet,arc,waist.metric_id,a.observe)
    result.update(source=sha(__file__),target=waist.metric_id,reference=sha(a.reference),field=sha(a.out),
        shoulder=inlet.archive,upper=row['upper'],modes=a.mode,requested=a.vend,coverage=float(arc.inverse(st[-1])),
        initial=m.inlet_checks,clamped_raw_jet_gap=raw,profile_check=arc.table_error,
        solver=sol.message,model_last=m.section(st[-1],ys[-1]))
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('shoulder',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--vend',type=float,default=.12);p.add_argument('--panels',type=int,default=256)
    p.add_argument('--angles',type=int,default=160);p.add_argument('--mode',type=int,default=32)
    p.add_argument('--cells',type=int,default=96);p.add_argument('--max-step',type=float,default=.0005)
    p.add_argument('--observe',type=int,default=241)
    run(p.parse_args())
