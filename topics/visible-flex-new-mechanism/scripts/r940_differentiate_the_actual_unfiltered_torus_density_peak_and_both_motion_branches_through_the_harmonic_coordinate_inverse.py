"""Differentiate the unfiltered log-density maximum and both signed motion witnesses through the actual harmonic atlas."""
import numpy as np
from scipy.ndimage import spline_filter
from scipy.special import logsumexp
import normal_density as base
import true_density as ds
import exact_periods as hp
import geometry as E
from harmonic_world import grid,wrapcoef,pull
from sections import signed_witness

def stress_from_chart(o,rhs):
    grad=np.stack([hp.gradient(o.solve(rhs[:,:,i]),o.k,o.l) for i in range(2)],axis=-1)
    mat=grad@ds.transpose(o.D);mat=-.5*(mat+ds.transpose(mat))
    return .5*np.sum(mat*o.C,axis=(-1,-2))[...,None,None]*o.inverse-o.density[...,None,None]*(o.inverse@mat@o.inverse)

def soft(o,reference,translation,loads=False):
    d=np.linalg.det(o.D);J=o.density;A=J.mean();N=J.size
    if d.min()<=0:raise ArithmeticError('reversed harmonic coordinates')
    v=reference.eval(o.U+translation,1);w=np.log(J/(d*A))-v[...,0]
    beta=17.;pe=np.exp(beta*w);ne=np.exp(-beta*w)
    z=.5*np.mean(d*(pe+ne));reg=.17
    phi=(pe+ne)/(2*beta*z)+reg*w*w/2
    dp=(pe-ne)/(2*z)+reg*w
    value=np.log(z)/beta+reg*np.mean(d*w*w)/2
    out=dict(energy=float(value),max_abs_log_density=float(abs(w).max()),rms=float(np.mean(d*w*w)**.5),
             chartdet=float(d.min()),total_chart_degree=float(d.mean()),area=float(A))
    if not loads:return out
    a=d*dp;vJ=a/J-a.mean()/A;s=-a[...,None]*v[...,1:3]
    cof=(d*(phi-dp))[...,None,None]*ds.transpose(np.linalg.inv(o.D))
    rhs=np.stack([s[:,:,i]+hp.minusdiv(cof[:,:,:,i],o.k,o.l) for i in range(2)],axis=-1)
    S=.5*(J*vJ)[...,None,None]*o.inverse+stress_from_chart(o,rhs)
    return out,2*S@o.T/N,s.mean(axis=(0,1))

def stable_witness(first,last,hand):
    r=signed_witness(first,last,hand);ids=np.array(r['labels'],int);wo=np.array(r['weights'])
    extra=np.unique(np.linspace(0,len(first)-1,17,dtype=int));sel=np.unique(np.r_[ids,extra])
    w0=np.zeros(len(sel));w0[np.searchsorted(sel,ids)]=wo;w1=np.zeros(len(sel))
    w1[np.searchsorted(sel,extra)]=1.+.78*np.cos(np.arange(len(extra))*1.773+.37)
    w1/=w1.sum()
    for alpha in (0.,.0005,.002,.007,.02,.06):
        w=(1-alpha)*w0+alpha*w1;w/=w.sum();a=first[sel];b=last[sel]
        x=w@a;y=w@b;A=a-x;B=b-y
        U,sv,V=np.linalg.svd(A.T@(w[:,None]*B));sig=hand*np.sign(np.linalg.det(U@V));gap=sv[1]+sig*sv[2]
        if gap<8e-5*max(1.,sv[0]):continue
        rot=(U*np.array([1.,1.,sig]))@V;t=y-x@rot
        if not np.isclose(np.linalg.det(rot),hand,atol=2e-12):raise ArithmeticError('pose sign')
        val=np.sqrt(w@(np.sum((a@rot+t-b)**2,axis=1)))
        return dict(sign=hand,lower=float(val),labels=sel.tolist(),weights=w.tolist(),T=rot.tolist(),translation=t.tolist(),rotation_gap=float(gap),regularizing_mass=float(alpha))
    raise ArithmeticError('no separated signed Procrustes optimizer for retained weights')

def marked_load(st,h,shift,first):
    o,T,L,dL,_=st.linear(h);N=o.density.size;scale=np.sqrt(st.ref.A/o.density.mean())
    fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*N)
    dl=-.5*st.deriv(fa,L,dL,T)
    raw=grid(*st.sh).reshape(-1,2);U=wrapcoef(o.U.reshape(-1,2)-raw,*st.sh)
    pos,du=pull(U,st.z-shift);s=base.Samples(st.c,pos,st.n,st.b);W=s.field(h)
    y=scale*W[:,0]@L.T;values=[];jac=[];cert=[]
    for hand in [1,-1]:
        rec=stable_witness(first,y,hand);ids=np.array(rec['labels'],int)
        w=np.array(rec['weights']);v=rec['lower']
        force=w[:,None]*(y[ids]-first[ids]@np.array(rec['T'])-np.array(rec['translation']))/(v*st.cap)
        sample=base.Samples(st.c,pos[ids],st.n,st.b)
        gdirect=np.sum((sample.basis.b[0].T@(force@L*scale))*st.n,axis=-1)
        gdirect+=np.einsum('hij,ij->h',dL,np.einsum('ai,aj->ij',force,W[ids,0]*scale))
        gdirect+=np.sum(force*y[ids])*dl
        gx=np.einsum('ai,aji->aj',force,W[ids,1:3]@L.T)*scale
        pin=-np.linalg.solve(ds.transpose(du[ids]),gx[...,None])[...,0]
        bb=E.Basis(pos[ids],*st.sh,0).b[0]
        gs=(bb.T@pin).reshape(*st.sh,2)
        rhs=N*np.stack([spline_filter(gs[:,:,j],order=5,mode='grid-wrap') for j in range(2)],axis=-1)
        F=2*stress_from_chart(o,rhs)@o.T/N
        gdirect+=st.deriv(F,L,dL,T)
        values.append(v/st.cap);jac.append(np.r_[gdirect,pin.sum(0)]);cert.append(rec)
    return np.array(values),np.array(jac),cert
