"""Separate the positive uncertainty contributions on the corrected signed trial."""
from pathlib import Path
import json
import numpy as np
import sys
here=Path(__file__).resolve().parent
path=here/'2026-12-07-e68bc6c3-R580-material47-response-certification.py'
src=path.read_text()
def one(a,b):
    global src
    if src.count(a)!=1: raise ValueError(a)
    src=src.replace(a,b)
one("scope={};exec(source.replace(",'''scope={}
for line,addendum in [
    ("        h=np.diff(self.grid);delta=omega=0.", "        self.signed_delta2=0.\\n"),
    ("            delta+=fsum(", "            self.signed_delta2+=fsum((abs(diff)+2e-12*sums+1e-240)**2)*(1+2e-11)\\n"),
    ("        err=sqrt(self.weak2)", "        self.center_norm=sqrt(omega);self.accumulation_norm=sqrt(delta/.00003203295)\\n")
]:
    if addendum is not None:
        if source.count(line)!=1:raise ValueError(line)
        source=source.replace(line,addendum+line)
exec(source.replace(''')
one("for start in range(0,N,48):", """positive=np.zeros((len(grid),n)); flux=np.zeros((len(grid)-1,n)); value2=np.zeros_like(flux); evol=np.zeros((len(grid)-1,n,5));cum=np.zeros((len(grid)-1,n,2));names=['gradient model','value model','signed forcing value','signed forcing flux','unused']
for start in range(0,N,48):""")
one("    samples=[]", """    h=(R[ix]-L[ix])[:,None]
    dp=P.e[:,:,0];dq=Q.e[:,:,0]
    np.add.at(evol[:,:,0],i,h*dp*dp/nu)
    np.add.at(evol[:,:,1],i,h*dq*dq/(nu*omega))
    samples=[]""")
one("    measure.add_piece(b,P,Q,L[ix],R[ix],i,tx)", """    sf=samples[0].e[:,:,0] if is_shell else f.e[:,:,0]
    np.add.at(evol[:,:,2],i,h*sf*sf/(nu*omega))
    if is_shell:
        np.add.at(evol[:,:,3],i,h*samples[1].e[:,:,0]**2/nu)
    np.add.at(cum[:,:,0],i,h*P.e[:,:,0]**2/nu)
    np.add.at(cum[:,:,1],i,h*Q.e[:,:,0]**2/(nu*omega))
    pmax=P.e[:,:,0];qmax=Q.e[:,:,0];mid=L[ix]+(R[ix]-L[ix])/2
    hi=grid[i+1]-grid[i]
    left=np.maximum(0.,(grid[i+1]-mid)/hi)+1e-11
    right=np.maximum(0.,(mid-grid[i])/hi)+1e-11
    np.add.at(positive,i,(h*left[:,None])*qmax)
    np.add.at(positive,i+1,(h*right[:,None])*qmax)
    np.add.at(flux,i,h*pmax)
    np.add.at(value2,i,h*qmax*qmax)
    measure.add_piece(b,P,Q,L[ix],R[ix],i,tx)""")
one("rN=math.hypot", """from scipy.linalg import solve_banded
hh=np.diff(grid)
if np.max(hh)**2*max(omega)>=6: raise ValueError('Riesz positivity')
def pos_riesz(v):
    bounds=[]
    for k,(mass,om) in enumerate(zip(nu,omega)):
        main=mass/hh+mass*hh*om/3
        band=np.zeros((3,len(grid)));band[1,:-1]+=main;band[1,1:]+=main
        band[0,1:]=band[2,:-1]=-mass/hh+mass*hh*om/6
        f=v[:,k]
        z=solve_banded((1,1),band,f,check_finite=False)
        d=np.diff(z);zm=(z[1:]+z[:-1])/2
        rn=np.sqrt(np.sum(mass*(d*d/hh+om*hh*(zm*zm+d*d/12))))
        h0=mass*om*hh
        wl=-mass*d/hh+h0*(z[:-1]/3+z[1:]/6)
        wr=mass*d/hh+h0*(z[:-1]/6+z[1:]/3)
        e=f.copy();e[:-1]-=wl;e[1:]-=wr
        we=abs(f)+1e-240
        for j0 in range(2):we[j0:j0+len(hh)]+=mass*abs(d)/hh+h0*(abs(z[:-1])+abs(z[1:]))
        ev=(np.linalg.norm(abs(e)+2e-12*we)/np.sqrt(mass*om*min(hh)/6))*(1+2e-11)
        bounds.append(rn*(1+2e-11)+ev+1e-222)
    return np.array(bounds)
qpos=pos_riesz(positive*(1+3e-11))
pavg=np.sqrt(np.sum(flux**2/(hh[:,None]*nu),axis=0))*(1+3e-11)
newErr=min(np.sqrt(measure.weak2)*(1+2e-11),np.linalg.norm(pavg+qpos)*(1+3e-11))
nodeRad=pos_riesz(measure.node_error*(1+3e-11))
centerNew=measure.center_norm+min(measure.accumulation_norm,np.linalg.norm(nodeRad)*(1+3e-11)+math.sqrt(measure.signed_delta2/.00003203295)*(1+3e-11))
small=math.hypot((centerNew+newErr)*(1+2e-11)+edge,upper_norm(gr))*(1+3e-11)
print('POSITIVE_MATERIAL47_NODAL',json.dumps(dict(kind=kind,sha=hashlib.sha256(blob).hexdigest(),
    nodal=small,modelGradient=np.linalg.norm(pavg),modelValue=np.linalg.norm(qpos),signedCentre=measure.center_norm,
    signedResidual=measure.accumulation_norm,edge=edge,modelCombined=newErr,
    cap=1.000008*upper_norm(er/sd),parameterCap=.000011165*abs(eta),
    separateTrace=bd[:,0].tolist(),nonconstTrace=[upper_norm(bd[i,1:]*sd[1:]) for i in [0,1]],gauge=gr.tolist())),flush=True)
print('NODAL_BUDGET',json.dumps(dict(role=kind,sha=hashlib.sha256(blob).hexdigest(),
    centered=measure.center_norm,accumulation=measure.accumulation_norm,
    interval=math.sqrt(measure.weak2),components=np.sqrt(evol.sum((0,1))).tolist(),
    loadByMode=np.sqrt(evol[:,:,2].sum(0)).tolist(),edges=edge,
    capMoments=1.000008*upper_norm(er/sd),etaCap=.000011165*abs(eta),
    endpointFree=[upper_norm(bd[k,1:]*sd[1:]) for k in [0,1]],gauges=gr.tolist(),
    totalFluxValue=np.sqrt(cum.sum((0,1))).tolist())),flush=True)
rN=math.hypot""")
# Only the new local sources, the centred nodal Riesz error and boundary split are read.
src=src[:src.index('rN=math.hypot')]
exec(compile(src,str(path),'exec'),dict(globals(),__file__=str(path)))
