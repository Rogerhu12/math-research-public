"""Whole one-port shape and spatial response to the twelve positive metric controls.
Floating field solve. JSON reports the spatial seam discrepancy before measuring
the unjoined developed image. The fixed cap coefficients and both metric end
slopes are held fixed as the twelve interior log-k parameters change.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu

p=Path(__file__).with_name(Path(__file__).name.replace("polar-metric-and-image","positive-pole"))
spec=importlib.util.spec_from_file_location("onepole",p)
pole=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pole)
BASE=np.array([2.2825243771163497,-0.012599232334899624,-2.629373543263175,-1.9122196464547287,-2.6901367093175095,0.8478493641136977,-2.2870431522177217,-2.5758819036760414,-2.8030806981879333,-2.535115213471465,-2.830313543676951,-1.6645393571159155])

def field(lower,parameters,n,nc,tail,extra=None):
    args=(lower,.626,5.,12.,.025,.04,0.,list(parameters),n,nc)
    obj,dat=pole.continued(*args,tail)
    if extra is not None and dat["extra"]!=extra:
        obj,dat=pole.continued(*args,(extra-.5)*obj.dt)
    assert extra is None or dat["extra"]==extra
    return obj,dat

def sample_image(obj,x,dat,old,witness,south):
    n=obj.n
    f=x[:-1].reshape(obj.m+1,obj.width)
    angle=np.linspace(0,np.pi/4,len(old))
    j=np.arange(n)[:,None]
    mid=(f[:-1]+f[1:])/2
    qc=(2/n)*np.cos(j*(np.arange(n)+.5)*np.pi/n)
    qc[0]/=2
    q=(mid[:,:n]@qc.T)@np.cos(4*j*angle)
    js=j[1:]
    pc=(2/n)*np.sin(js*np.arange(1,n)*np.pi/n)
    v=(mid[:,n:]@pc.T)@np.sin(4*js*angle)
    if q.min()<=0:raise ValueError("spectral angular interpolation crossed Q=0")
    ss=(obj.rad["k"][:,None]+v*v)/q
    shape=(np.hypot(ss-q,2*v)+ss+q)/(2*obj.rad["w"][:,None])
    er=np.c_[np.cos(angle),np.sin(angle),np.zeros(len(angle))]
    et=np.c_[-np.sin(angle),np.cos(angle),np.zeros(len(angle))]
    ez=np.array([0.,0.,1.]);u=obj.rad["uNodes"][-1];qr=obj.qrot[-1]
    U=u*er+qr*ez;V=et;N=-qr*er+u*ez
    dep=dat["cutW"]*dat["radiusRatio"]**2*np.sqrt(dat["capAlpha"])/2
    X=obj.rad["wEnd"]*er-dep*ez
    image=[X.copy()]
    for i in range(obj.m-1,-1,-1):
        g=np.hypot(ss[i],v[i])[:,None];a=ss[i,:,None]/g;b=v[i,:,None]/g
        t=g*obj.dt;ct=np.cos(t);st=np.sin(t)
        T=a*U+b*V
        X+=obj.rad["w"][i]*(-obj.dt*U+a*((obj.dt-st/g)*T+(1-ct)/g*N))
        diff=(ct-1)*T-st*N
        U+=a*diff;V+=b*diff;N=st*T+ct*N
        image.append(X.copy())
    image=np.array(image)
    shift=float(np.mean(old[:,2]-X[:,2]));image[:,:,2]+=shift
    rms=float(np.sqrt(np.mean(np.sum((image[-1]-old[:,:3])**2,axis=1))))
    fg=float(np.max(np.linalg.norm(U-old[:,3:6],axis=1)))
    c=(south+shift)/2
    diam=2*float(np.max(np.sqrt(np.sum(image[:,:,:2]**2,axis=2)+(image[:,:,2]-c)**2)))
    # All eight D4 copies of the fundamental wedge. A single physical point is
    # tested against the developed upper surface in the lower cap's axial frame.
    dmin=np.inf
    for sign in [-1.,1.]:
        for rot in range(4):
            ca=np.cos(np.pi*rot/2);si=np.sin(np.pi*rot/2)
            hx=image[:,:,0];hy=sign*image[:,:,1]
            d2=(ca*hx-si*hy-witness[0])**2+(si*hx+ca*hy-witness[1])**2+(image[:,:,2]-witness[2])**2
            dmin=min(dmin,float(np.sqrt(d2.min())))
    return dict(peak=float(shape.max()),positiveQ=float(q.min()),northElevation=shift,
                southElevation=south,localSphereDiameter=max(diam,shift-south),newImageDistanceToWitness=dmin,
                pointSeamRms=rms,pointSeamSup=float(np.max(np.linalg.norm(image[-1]-old[:,:3],axis=1))),
                meridianVectorSeamSup=fg,axisHeightErrorsAfterMeanShift=(image[-1,[0,-1],2]-old[[0,-1],2]).tolist())

def run(args):
    lower=pole.mid.helper.read_port(args.lower)
    old=np.array(json.loads(Path(args.lower).read_text())["f"])
    pars=np.array(json.loads(args.controls)) if args.controls else BASE
    obj,dat=field(lower,pars,args.n,args.nc,args.tail)
    info=obj.solve();assert info["achieved"]==1
    x=obj.x;n=obj.n;w=obj.width
    resid,J=obj.residual(x,1,True)
    solver=splu(J);h=1.e-5
    rhs=[];pert=[]
    # End radius, integration period, metric samples and finite polar-boundary
    # value all change. Rebuilding both metrics differentiates every such row.
    for j in range(len(pars)):
        d=np.zeros_like(pars);d[j]=h
        plus=field(lower,pars+d,n,args.nc,args.tail,dat["extra"])
        minus=field(lower,pars-d,n,args.nc,args.tail,dat["extra"])
        rhs.append((minus[0].residual(x,1)-plus[0].residual(x,1))/(2*h))
        pert.append((plus,minus))
    dx=solver.solve(np.array(rhs).T)
    G=np.vstack((dx[n:w,:],dx[-1:]))
    obs=lambda o,y,z:sample_image(o,y,z,old,args.witness,args.south)
    nominal=obs(obj,x,dat)
    geo={}
    for j,(up,dn) in enumerate(pert):
        a=obs(up[0],x+h*dx[:,j],up[1])
        b=obs(dn[0],x-h*dx[:,j],dn[1])
        for key in ["peak","northElevation","localSphereDiameter","newImageDistanceToWitness","pointSeamRms"]:
            geo.setdefault(key,[]).append((a[key]-b[key])/(2*h))
    return dict(controls=pars.tolist(),n=n,nc=args.nc,extra=dat["extra"],
                phiP=(np.arange(1,n)*np.pi/n).tolist(),rawPthenC=G.tolist(),
                pResidual=(x[n:w]-obj.pl).tolist(),meanCorrection=x[-1],
                geometry=nominal,geometryJac=geo,
                details="Perturb additive interior log-k spline controls in the order listed. Rows are raw delta P_pred at phiP then delta c. Re-solve the unjoined geometry after any finite parameter step.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower");ap.add_argument("output")
    ap.add_argument("--n",type=int,default=72);ap.add_argument("--nc",type=int,default=66)
    ap.add_argument("--tail",type=float,default=3.9);ap.add_argument("--controls")
    ap.add_argument("--south",type=float,default=-.61647427)
    ap.add_argument("--witness",nargs=3,type=float,default=[2.0316201,.0000448,1.2651676])
    a=ap.parse_args();z=run(a)
    Path(a.output).write_text(json.dumps(z,separators=(",",":")))
    print(json.dumps(z["geometry"]))
