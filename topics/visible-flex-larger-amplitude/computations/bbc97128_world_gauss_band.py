"""Audit the intrinsic curvature of the same Cartesian surface on the changed true-metric band."""
import argparse,json
import numpy as np
from bbc97128_crossed_cap_body import current,CurvedRaw,SLOTS,REF,sha
from bbc97128_smooth_waist_metric import Smooth,END

def oracle(fields):
    """Return the Gauss curvature and its gradient in the five world jets; all fields have axes (world,angle)."""
    _,S,V,A,B,C=fields
    cross=lambda a,b:np.cross(a.T,b.T).T
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)
    U=cross(S,V);q=dot(U,U)
    if np.min(q)<=1.e-18:raise ArithmeticError('degenerate surface jet')
    l=dot(U,A);m=dot(U,B);n=dot(U,C);k=(l*n-m*m)/(q*q)
    P=(n*A+l*C-2*m*B)/(q*q)-4*k*U/q
    return k,(cross(V,P),cross(P,S),n*U/(q*q),-2*m*U/(q*q),l*U/(q*q))

def inspect(ref,path,per,nu):
    raw=current(path,ref);g=Smooth(ref,nu);u=2*np.pi*np.arange(nu)/nu
    ts=np.unique(np.r_[0.,np.arange(1,int(np.floor(END*raw.j*per))+1)/(raw.j*per),.108,.127,.18,END])
    rows=[];err=0.;energy=[];err_by_station=[];dy=np.arange(18).reshape(6,3,1)
    for t in ts:
        a=np.stack([raw.at([t],u,i,j)[:,0]/raw.l**i for i,j in SLOTS]);k,grad=oracle(a)
        P=np.sin((.53+dy)*(1.1+u))*.018
        h=2.e-5
        if len(rows)%19==0:
            actual=(oracle(a+h*P)[0]-oracle(a-h*P)[0])/(2*h)
            pred=sum(np.einsum('ij,ij->j',v,p) for v,p in zip(grad,P[1:]))
            err=max(err,float(np.max(abs(actual-pred))))
        q=g.arc.at(t)/g.S;r=np.polynomial.polynomial.polyval(q,g.coeff)
        K=-np.polynomial.polynomial.polyval(q,g.dd)/r
        j=int(np.argmax(abs(k-K)));v=np.linalg.norm(a[2],axis=0);weight=v/v.sum()
        mean=k@weight;e=np.sqrt(((k-K)**2)@weight);band=np.sqrt(((k-mean)**2)@weight)
        entry=dict(t=float(t),K_target=float(K),K_range=[float(k.min()),float(k.max())],
                   error_peak=float(abs(k[j]-K)),peak_u=float(u[j]),material_weighted_rms=float(e),angular_rms=float(band))
        rows.append(entry);energy.append(e*e);err_by_station.append(np.max(abs(k-K)))
    trap=getattr(np,'trapezoid',None)
    if trap is None:trap=np.trapz
    arc=np.array([g.arc.at(t) for t in ts])
    return dict(path=str(path),angular_grid=nu,stations=len(ts),band_end=END,finite_difference_gradient_error=err,
                rms_over_physical_meridian=float(np.sqrt(trap(energy,arc)/arc[-1])),
                waist=rows[0],peak=max(rows,key=lambda x:x['error_peak']),
                near_zero=[row for row in rows if row['t'] in (.108,.127,.18)],
                highest_unweighted_stations=sorted(rows,key=lambda x:-x['error_peak'])[:5])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ref');p.add_argument('world',nargs='+')
    p.add_argument('--nu',type=int,default=256);p.add_argument('--per',type=int,default=10);a=p.parse_args()
    if sha(a.ref)!=REF:raise ValueError('wrong reference')
    ref=CurvedRaw(a.ref)
    for path in a.world:print(json.dumps(inspect(ref,path,a.per,a.nu)),flush=True)
if __name__=='__main__':main()
