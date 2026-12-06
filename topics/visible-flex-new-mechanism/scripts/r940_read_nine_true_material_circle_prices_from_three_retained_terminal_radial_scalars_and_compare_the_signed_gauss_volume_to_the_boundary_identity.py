"""Localize the signed radial Gauss defect at complete true material receiving contours.

Only radial two-jets stored with the already reconstructed worlds are read.
No belt, surface field or physical PDE is solved again.
"""
from pathlib import Path
import json
import numpy as np
import focus
from focus import h,surf

def state(r,k):
    f=h.mul(r,r)/2;p=r[:,1:3];lam=1-np.sum(p*p,axis=1);w=r[:,0]*np.sqrt(lam)
    B=np.copy(f[:,3:6]);B[:,[0,2]]-=1;B/=w[:,None]
    det=B[:,0]*B[:,2]-B[:,1]**2
    return np.sqrt(lam)/r[:,0]**2,(det-k)/np.sqrt(lam),B,lam
def edge(ref,row,r,B,lam,initial=False):
    n=len(ref.s);ids=np.arange(row*n,(row+1)*n)
    g=ref.raw[row];speed=np.linalg.norm(g[:,2],axis=1)
    T=g[:,2]/speed[:,None];E=g[:,1]-T*np.sum(g[:,1]*T,axis=1)[:,None];E/=np.linalg.norm(E,axis=1)[:,None]
    e0=ref.table[ids,3:9].reshape(n,2,3);t=np.einsum('nij,nj->ni',e0,T);e=np.einsum('nij,nj->ni',e0,E)
    kg=np.sum(g[:,5]*E,axis=1)/speed**2
    a=np.sum(r[ids,1:3]*t,axis=1);b=np.sum(r[ids,1:3]*e,axis=1)
    hTT=np.sum(B[ids]*np.c_[t[:,0]**2,2*t[:,0]*t[:,1],t[:,1]**2],axis=1)
    den=(np.sqrt(lam[ids])*kg-b*hTT)*speed/(1-a*a)
    return [float(surf.cap.PERIOD*den[::skip].mean()) for skip in (1,2,4)]
def stat(ref,area,r0,r):
    B0=ref.table[:,12:15];K=B0[:,0]*B0[:,2]-B0[:,1]**2
    base,_,b0,la0=state(r0,K);den,signed,B,lam=state(r,K)
    n=len(ref.s);ret=len(ref.y)*n;num=len(r);results=[]
    cuts=[int(np.argmin(abs(ref.y-v))) for v in (.30,.34,.46,.62,.79,.96,1.11,1.22,1.34)]
    target=abs(focus.solid_angle(ref.hard.j,surf.cap.PERIOD))
    for i in cuts:
        # The initial subtraction makes each tail exactly consistent at zero
        # phase. Other phases still have finite surface and line quadrature.
        w=area.copy();w[:i*n]=0
        if i:w[i*n:(i+1)*n]*=.5
        original=abs(focus.solid_angle(ref.raw[i],surf.cap.PERIOD))
        A=original+float(w@(den-base))
        k0=edge(ref,i,r0,b0,la0);k1=edge(ref,i,r,B,lam)
        line=A-original+k1[0]-k0[0]
        results.append(dict(y=float(ref.y[i]),area=A,original_angular_area=original,
            contour_source=line,raw_contour_source=A-2*np.pi+k1[0],
            volume_source=float(w@signed),positive=float(w@np.maximum(signed,0)),
            negative=float(w@np.minimum(signed,0)),boundary_integrals_384_192_96=k1,
            zero_control=float(original-2*np.pi+k0[0])))
    tail=np.array([v['contour_source'] for v in results]);integrands=np.r_[tail[:-1]-tail[1:],tail[-1]]
    return dict(target=target,whole_area=results[0]['area'],whole_minus_rim=results[0]['area']-target,
        whole_contour=tail[0],whole_volume=float(area@signed),cap=tail[-1],returning=tail[0]-tail[-1],
        complete_contour_total_variation=float(abs(integrands).sum()),signed_bands=integrands.tolist(),contours=results,
        absolute_volume=float(area@abs(signed)))
def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95)
    j,xi,r0,_=h.reference_fields(ref,None,'reference');bd=h.Boundary(ref.raw[0],ref.hard.j)
    area,meta=h.weights(xi,bd);report={}
    for file in Path('scalars').glob('*.npz'):
        dat=np.load(file);r=dat['radial_two_jet'] if 'radial_two_jet' in dat else dat['r']
        if len(r)!=len(ref.table) or not np.array_equal(dat['labels'],ref.labels):raise ValueError(file.name)
        rec=stat(ref,area,r0,r);report[file.stem]=rec
        print('SIGNED_RECEIVER_BANDS',json.dumps({k:v for k,v in rec.items() if k!='contours'}|dict(tag=file.stem)),flush=True)
    if len(report)!=3:raise ValueError('the three genuinely different terminal radial fields must all be present')
    (out/'three-terminal-full-contour-prices.json').write_text(json.dumps(dict(quadrature=meta,fields=report),indent=2))
if __name__=='__main__':main()
