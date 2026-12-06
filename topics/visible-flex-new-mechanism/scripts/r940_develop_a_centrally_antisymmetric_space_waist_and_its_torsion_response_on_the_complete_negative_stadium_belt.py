"""Nonplanar central-symmetric geodesic data and their full isometric belt response."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import numpy as np
from scipy.integrate import quad

D = .18
W = .30
BUMP_WIDTH=1.4
BUMP_CENTER=np.pi/2+.04
NORMALIZATION=25.

def load_source(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def bump(theta):
    # The two compact supports are separated by pi. The raised fourth power
    # matches zero to third order and gives C1 torsion at the support edges.
    theta=np.asarray(theta)
    q=(theta-BUMP_CENTER+np.pi)%(2*np.pi)-np.pi
    flip=abs(q)>np.pi/2
    q=np.where(flip,q-np.sign(q)*np.pi,q)
    sign=np.where(flip,-1.,1.)
    use=abs(q)<BUMP_WIDTH/2
    ang=2*np.pi*(q/BUMP_WIDTH+.5); k=2*np.pi/BUMP_WIDTH
    v=(3-4*np.cos(ang)+np.cos(2*ang))/8
    dv=k*(4*np.sin(ang)-2*np.sin(2*ang))/8
    ddv=k*k*(4*np.cos(ang)-4*np.cos(2*ang))/8
    return tuple(np.where(use,sign*t,0.) for t in (v,dv,ddv))

def pupil(phase,model):
    def price(theta):
        r=1+22*((1-phase)*np.cos(theta)**64+phase*np.sin(theta)**64)
        return float(r*bump(theta)[0])
    ends=(0.,np.pi/2,np.pi)
    vals=[]
    for a,b in zip(ends,ends[1:]):
        knots=[t for t in (BUMP_CENTER-BUMP_WIDTH/2,BUMP_CENTER+BUMP_WIDTH/2)
               if a<t<b]
        vals.append(quad(price,a,b,points=knots,epsabs=2e-13)[0])
    A=(1-phase)*model.STRONG+phase*model.WEAK
    B=(1-phase)*model.WEAK+phase*model.STRONG
    return np.linalg.solve(np.array([[A,B],[-A,B]]),-np.array(vals))

def initial(n,phase,eps,eta,model):
    shat=np.arange(n)*model.PERIOD/n
    s=(shat+eta)%model.PERIOD
    x,z,ct,st,curv,_=model.circle(s,phase)
    theta=np.arctan2(st,ct)
    g,gp,gpp=bump(theta);v=pupil(phase,model)
    f=(g+v[0]*ct+v[1]*st)/NORMALIZATION
    fp=(gp-v[0]*st+v[1]*ct)/NORMALIZATION
    fpp=(gpp-v[0]*ct-v[1]*st)/NORMALIZATION
    sine=eps*f;cosine=np.sqrt(1-sine*sine)
    dp=eps*fp/cosine
    dpp=eps*fpp/cosine+eps**2*fp**2*sine/cosine**3
    zero=np.zeros_like(x);ey=np.broadcast_to([0.,1.,0.],(n,3))
    T0=np.stack((ct,zero,st),axis=1);N0=np.stack((-st,zero,ct),axis=1)
    T=cosine[:,None]*T0+sine[:,None]*ey
    elev=-sine[:,None]*T0+cosine[:,None]*ey
    norm=np.sqrt(cosine**2+dp**2)
    N=(cosine[:,None]*N0+dp[:,None]*elev)/norm[:,None]
    V=np.cross(N,T)
    k=curv*norm
    torsion=-curv*(cosine*dpp+sine*(cosine**2+2*dp**2))/(norm**2)
    p,q=(D+torsion)/k,(D-torsion)/k
    if np.min(np.r_[p,q])<=0:raise ValueError('angle crossed branch')
    freq=2j*np.pi*np.fft.fftfreq(n,d=model.PERIOD/n)
    delta=np.fft.fft(T-T0,axis=0);closure=abs(delta[0]).max()/n
    delta[0]=0;delta[1:]/=freq[1:,None]
    C=np.stack((x,zero,z),axis=1)+np.fft.ifft(delta,axis=0).real
    state=np.column_stack((np.arctan(p),np.arctan(q),C,T,V,N))
    def ds(a):return np.fft.ifft(freq[:,None]*np.fft.fft(a,axis=0),axis=0).real
    return shat,state,ds,dict(max_torsion=float(abs(torsion).max()),
        min_k=float(k.min()),max_k=float(k.max()),closure=float(closure),tilt_compensation=v.tolist())

def integrate(n,steps,phase,eps,eta,model,belt):
    s,Y,ds,info=initial(n,phase,eps,eta,model)
    dt=W/steps
    dst={k:[] for k in ('jets','N','kappa','S','support','frame')}
    res=0.
    for i in range(steps+1):
        v=dt*i
        if i%(steps//12)==0:
            jj,N,kk,err=belt.output(v,Y,ds)
            p,q,k,m,nc=belt.parts(v,Y)
            SS=np.stack((k[:,0],m[:,0],m[:,0],nc[:,0]),axis=1).reshape(-1,2,2)
            hh=-np.sum(jj[:,0]*N,axis=1)
            for key,value in zip(dst,(jj,-N,kk,SS,hh,Y.copy())):dst[key].append(value)
            res=max(res,*map(float,err))
        if i<steps:
            a=belt.rhs(v,Y,ds);b=belt.rhs(v+dt/2,Y+dt*a/2,ds)
            c=belt.rhs(v+dt/2,Y+dt*b/2,ds);e=belt.rhs(v+dt,Y+dt*c,ds)
            Y=Y+dt*(a+2*b+2*c+e)/6
    info['max_material_frame_residual']=res
    dst={k:np.asarray(v) for k,v in dst.items()}
    return s,dst,info

def main(out,root):
    out.mkdir(parents=True,exist_ok=True)
    model=load_source(root/'r940_evaluate_the_complete_asymmetric_plane_cut_stadium_caps_with_physical_six_jets_and_two_regular_material_charts.py','marked_stadium_cap')
    belt=load_source(root/'r940_transport_two_opposed_stadium_axes_through_an_entire_isometric_constant_negative_curvature_belt_in_all_phases.py','negative_collar')
    belt.D=D
    hist=[]
    for phase in (0.,.025,.10):
        eta=.32*phase/.95
        vgrid=np.linspace(0,W,13)
        results=[]
        for n,steps in ((512,192),(1024,384)):
            fields={}
            objects=[]
            for eps in (-.004,-.002,.002,.004):
                s,field,report=integrate(n,steps,phase,eps,eta,model,belt)
                fields[eps]=field;objects.append((eps,report))
            def deriv(key):
                rough=(fields[.004][key]-fields[-.004][key])/.008
                fine=(fields[.002][key]-fields[-.002][key])/.004
                return (4*fine-rough)/3, float(abs(fine-rough).max())
            vari={};diff={}
            for key in fields[.004]:
                vari[key],diff[key]=deriv(key)
            avg=sum(fields[eps]['support'] for eps in fields)/4
            det=np.linalg.det(vari['S'])
            dE=2*avg*det*np.cosh(D*vgrid)[:,None]
            energy=float(np.trapezoid(dE.mean(axis=1)*model.PERIOD,vgrid))
            if not np.isfinite(energy): raise ValueError('nonfinite actual response')
            results.append((vari,energy))
            if n==1024:
                err={key:float(np.max(np.abs(f[ :,::2]-results[0][0][key]))) for key,f in vari.items()}
                stem='nonplanar-odd-control-phase-'+str(phase).replace('.','p')
                np.savez_compressed(out/(stem+'-initial-and-outer-response.npz'),s=s,v=vgrid,
                    phase=phase,eta=eta,eps=np.array([-.004,-.002,.002,.004]),
                    **{'delta_'+k:v for k,v in vari.items()},
                    **{'true_'+k:np.stack([fields[e][k] for e in (-.004,-.002,.002,.004)]) for k in ('jets','N','S')})
                row=dict(phase=phase,eta=eta,energy=energy,coarse_energy=results[0][1],
                         refinement=err,finite_amplitude_difference=diff,
                         actual=objects)
                hist.append(row);print('WHOLE_NONPLANAR_WAIST_AND_BELT',json.dumps(row),flush=True)
    (out/'nonplanar-lift-report.json').write_text(json.dumps(hist,indent=2))
    print('SOURCE_SHA256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--out',type=Path,required=True)
    pa.add_argument('--root',type=Path,required=True);p=pa.parse_args();main(p.out,p.root)
