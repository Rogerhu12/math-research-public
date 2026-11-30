"""Impose the full actual Cartesian shoulder two-jet on a short annulus of the coupled polar disk."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from regular_cap_darboux import Discretization,R,METRIC,digest,write
from regular_cap_develop import theta_derivative,stack

def basis(t):
    coeff=np.array([[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
    return [[np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(c,k)) for c in coeff] for k in range(3)]
def tt(v,k):return theta_derivative(v,k).real
def ints(v,r):
    if np.iscomplexobj(v):return ints(v.real,r)+1j*ints(v.imag,r)
    return cumulative_simpson(v,x=r,axis=0,initial=0.)
def xyz(fr,vr):return np.stack([fr.real,fr.imag,vr],axis=-1)

def run(width,nr,na,cap,actual,b,H,save=False):
    i=np.arange(na)*(len(cap['theta'])//na);theta=cap['theta'][i]
    m,n=b.shape;m-=1;r=np.linspace(R-width,R,nr);t=(r-r[0])/width
    d=Discretization((r/R)**2,np.ones(nr),m,n,na);f,fields,h=d.fields(b,H)
    a,_,_,fr,P,D=fields;speed=np.sqrt(d.E-fr**2);ar=-P*np.sqrt(d.E)*a/(speed**2*np.sqrt(D))
    edge=cap['Xr'][i,:2];phase=np.unwrap(np.angle(edge[:,0]+1j*edge[:,1]))
    thetaI=ints(ar,r);angle=phase+thetaI-thetaI[-1];e=np.exp(1j*angle);yr=speed*e
    I=ints(yr,r);y=cap['X'][i,0]+1j*cap['X'][i,1]+I-I[-1]
    rr=a+d.w*d.wp*fr/d.E;ys=(d.w*d.wp-fr*rr)/speed
    yrr=(ys+1j*speed*ar)*e
    x=r/R;h0=R*.06395095586840946/8*(15*x*x/2-10*x**4/4+3*x**6/6);z=h0[:,None]-h0[-1]+h[0]@d.co
    pos=xyz(y,z);pr=xyz(yr,fr);prr=xyz(yrr,rr)
    pt=xyz(theta_derivative(y),P*d.r);prt=xyz(theta_derivative(yr),tt(fr,1))
    ptt=xyz(theta_derivative(y,2),tt(P*d.r,1))
    xc=actual['X']-actual['X'].mean(axis=0);zc=cap['X']-cap['X'].mean(axis=0)
    U,S,V=np.linalg.svd(zc[:,:2].T@xc[:,:2]);Q=U@V
    if not np.linalg.det(Q)>0:raise ValueError('Unexpected orientation')
    translate=actual['X'].mean(axis=0)-np.r_[cap['X'][:,:2].mean(axis=0)@Q,-cap['X'][:,2].mean()]
    for j,v in enumerate([pos,pr,pt,prr,prt,ptt]):
        v[...,:2]=v[...,:2]@Q;v[...,2]*=-1
        if j==0:v+=translate
    # P_j are values and first two radial derivatives needed to change the cap into the shoulder.
    delta=[]
    for j,k in enumerate(['X','Xr','Xrr']):
        z=cap[k].copy();z[:,:2]=z[:,:2]@Q;z[:,2]*=-1
        if j==0:z+=translate
        raw=actual[k]-z;ft=np.fft.rfft(raw,axis=0)
        # Retain all available ordinary resolved frequencies. For smaller validation grids resample this same field.
        modes=np.fft.rfftfreq(len(raw))*len(raw)
        delta.append([np.fft.irfft(ft*(1j*modes[:,None])**order,n=len(raw),axis=0)[i] for order in range(3)])
    funcs=basis(t)
    for (jr,jt),arr in zip([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)],[pos,pr,pt,prr,prt,ptt]):
        for k in range(3):
            arr+=width**(k-jr)*funcs[jr][k][:,None,None]*delta[k][jt][None,:,:]
    A=np.cross(pr,pt);A/=np.linalg.norm(A,axis=2)[:,:,None]
    dot=lambda u,v:np.einsum('ijk,ijk->ij',u,v)
    g11=dot(pr,pr);g12=dot(pr,pt)/d.r;g22=dot(pt,pt)/d.r**2
    a1=g11/d.E-1;a2=g12/np.sqrt(d.E);a3=g22-1
    metric=(abs(a1+a3)+np.hypot(a1-a3,2*a2))/2
    det=g11*g22-g12*g12;l=dot(prr,A);mm=dot(prt,A)/d.r;nn=dot(ptt,A)/d.r**2
    tr=(l*g22+nn*g11-2*mm*g12)/det;kg=(l*nn-mm*mm)/det
    curv=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*kg)))/2
    seam={k:float(np.linalg.norm(v[-1]-actual[k][i],axis=1).max()) for k,v in zip(['X','Xr','Xt','Xrr','Xrt','Xtt'],[pos,pr,pt,prr,prt,ptt])}
    mindex=np.unravel_index(metric.argmax(),metric.shape)
    result=dict(width=width,radial=nr,angular=na,max_metric=float(metric[mindex]),location=[float(r[mindex[0]]),float(theta[mindex[1]])],
        max_actual_principal_curvature=float(curv.max()),horizontal_jacobian_min=float(np.min(abs(np.cross(pr,pt)[:,:,2])/d.r)),
        physical_seam=seam)
    if save:return result,dict(X=pos,r=r,theta=theta,Q=Q,translation=translate)
    return result,None

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['joint','port','join','out']:p.add_argument('--'+k,type=Path,required=True)
    x=p.parse_args();x.out.mkdir(exist_ok=True,parents=True);f=x.joint/'cap-field.npz'
    data=json.loads((x.join/'verified-join.json').read_text());assert data['cap_field_sha256']==digest(f)
    with np.load(f) as z:b=z['b'];H=z['H'];assert z['metric'].item()==METRIC
    assert digest(x.port/'cut-cartesian.npz')==data['cut_sha256'] and digest(x.join/'cap-rim4096.npz')==data['cap_ring_sha256']
    with np.load(x.port/'cut-cartesian.npz') as z:actual={k:z[k].copy() for k in z.files}
    with np.load(x.join/'cap-rim4096.npz') as z:cap={k:z[k].copy() for k in z.files}
    coarse=[]
    for width in [.001,.002,.004,.008,.012,.016,.024,.032]:
        row,_=run(width,65,512,cap,actual,b,H);coarse.append(row)
    best=min(coarse,key=lambda q:q['max_metric'])['width']
    fine=[];final=None
    for nr,na in [(129,1024),(257,2048),(257,4096)]:
        row,final=run(best,nr,na,cap,actual,b,H,save=True);fine.append(row)
    dest=x.out/'cap-join-strip.npz';np.savez_compressed(dest,**final)
    ret=dict(metric_sha256=METRIC,field_sha256=digest(f),exact_input_cut_sha256=data['cut_sha256'],initial_grids=coarse,verification=fine,
        chosen_width=best,strip_sha256=digest(dest),
        scope='Finite sampled verification of the Hermite collar against the exact analytic definition by whole trace differences. Fixed metric refinement and continuous bounds require independent verification.')
    write(x.out/'hermite.json',ret);print(json.dumps(dict(widths=[[q['width'],q['max_metric']] for q in coarse],verification=fine,strip_sha256=ret['strip_sha256'])),flush=True)
if __name__=='__main__':main()
