"""Price sparse material displacements and actual return-side routes on the retained physical torus family."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

def weighted_alignment(X,Y,w):
    a=w@X
    b=w@Y
    C=(X-a).T@(w[:,None]*(Y-b))
    U,S,Vh=np.linalg.svd(C)
    R=U@Vh
    dr=(X-a)@R-(Y-b)
    squared=np.sum(dr*dr,axis=1)
    return float(w@squared),squared,R,b-a@R

def five_point_weights(X,Y,iterations=500):
    n=len(X)
    w=np.full(n,1./n)
    for step in range(iterations):
        val,area,R,t=weighted_alignment(X,Y,w)
        add=int(area.argmax())
        active=np.flatnonzero(w>1e-12)
        rem=int(active[area[active].argmin()])
        if area[add]-val<1e-10:
            break
        # Pair exchanges keep most of the mass on true marked sites; ordinary forward steps open new sites.
        if area[add]-area[rem]>1.5*(area[add]-val) and w[rem]>.00003:
            d=np.zeros(n);d[add]+=1;d[rem]-=1
            upper=w[rem]
        else:
            d=-w.copy();d[add]+=1
            upper=1.
        a=w@X;b=w@Y; ax=d@X;by=d@Y
        xy=X.T@(w[:,None]*Y);dxy=X.T@(d[:,None]*Y)
        trA=np.sum(X*X+Y*Y,axis=1)
        l=w@trA; dl=d@trA
        def f(s):
            am=a+s*ax;bm=b+s*by
            cov=xy+s*dxy-np.outer(am,bm)
            return -(l+s*dl-am@am-bm@bm-2*np.linalg.svd(cov,compute_uv=False).sum())
        res=minimize_scalar(f,method='bounded',bounds=(0,upper),options={'xatol':3e-11})
        t=min([(res.fun,res.x),(f(upper),upper),(f(0.),0.)])[1]
        w+=t*d
    # Discard negligible weights and keep an exactly documented finite lower witness.
    w[w<2e-7]=0.;w/=w.sum()
    val,sq,R,t=weighted_alignment(X,Y,w)
    ids=np.flatnonzero(w)
    return dict(lower=float(np.sqrt(max(0,val))),upper_here=float(np.sqrt(sq.max())),ids=ids.tolist(),weights=w[ids].tolist(),R=R.tolist(),translation=t.tolist(),iterations=step+1)

def raw_fields(F,z,q):
    r=z['par'][9];d=z['side'];cos=np.cos(q)[None,None,:,None];sin=np.sin(q)[None,None,:,None]
    return F['Gamma'][:,:,None,:]+r*(-d*cos*F['N'][:,:,None,:]+sin*F['returnB'][:,:,None,:])

def first_routes(F,z,q,initial):
    # Each complete longitude on q>=.60, q<=2*pi-.60 is literally the physical soft surface.
    # Use real Fourier position derivatives in u. Angular coordinate q is physical radial-normal angle here.
    X=raw_fields(F,z,q)
    i0=0 if initial==0 else -1
    ie=-1 if i0==0 else 0
    work=X[i0];end=X[ie];n,a=work.shape[:2]
    k=np.fft.fftfreq(n,1/n)
    uv=np.fft.ifft(np.fft.fft(work,axis=0)*(1j*k[:,None,None]),axis=0).real
    speed=np.linalg.norm(uv,axis=-1)
    delta=.5*(speed+np.roll(speed,-1,axis=0))*(2*np.pi/n)
    D=np.r_[np.zeros((1,a)),np.cumsum(delta,axis=0)]
    out=(-1e5,None)
    row=np.arange(0,n,4)
    for j in range(a):
        all_lon=abs(D[row,j,None]-D[None,row,j])
        lon=np.minimum(all_lon,D[-1,j]-all_lon)
        for l in range(a):
            all_l=abs(D[row,l,None]-D[None,row,l])
            lon_l=np.minimum(all_l,D[-1,l]-all_l)
            cost=np.minimum(lon,lon_l)+z['par'][9]*abs(q[j]-q[l])
            chord=np.linalg.norm(end[row,j,None,:]-end[None,row,l,:],axis=2)
            ix=np.unravel_index(np.argmax(chord-cost),cost.shape)
            if chord[ix]-cost[ix]>out[0] and (ix[0]!=ix[1] or j!=l):
                out=(float(chord[ix]-cost[ix]),[int(row[ix[0]]),float(q[j]),int(row[ix[1]]),float(q[l]),float(cost[ix]),float(chord[ix])])
    return out

def main():
    source=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    doc=json.loads((source/'actual-geometry-and-movement.json').read_text())
    q=np.r_[0,np.arange(2,15)*2*np.pi/16]
    result=[]
    for z in doc['held']:
        index=z['index']
        with np.load(source/f'actual-full-return-{index}.npz') as F:
            x=raw_fields(F,z,q)[[0,-1]]
            ix=1 if z['take_last_as_initial'] else 0
            X=x[ix].reshape(-1,3);Y=x[1-ix].reshape(-1,3)
            full=five_point_weights(X,Y)
            hard=five_point_weights(x[ix,:,0],x[1-ix,:,0],240)
            lon=first_routes(F,z,q[1:],ix)
            lens=np.array(z['raw_centerline_lengths'])
            d=z['D0'];stats=dict(index=index,D=d,par=z['par'],side=z['side'],pitches=z['pitches'],take_last_as_initial=z['take_last_as_initial'],geometry=z['geometry_ratio'],old_pair=z['material_ratio'],lower=full['lower']/d,upper=full['upper_here']/d,hard=hard['lower']/d,shape=z['diameter_change_ratio'],area_ratio=float(lens.max()/lens.min()),route=lon,full=full,hard_witness=hard,q=q.tolist())
            print('finite-rigid-witness',index,'geom/initialD',stats['geometry'],'macro lower/upper',stats['lower'],stats['upper'],'hard',stats['hard'],'diameter half change',stats['shape'],'area ratio',stats['area_ratio'],'best route excess',lon,flush=True)
            result.append(stats)
    (out/'physical-rigid-witnesses-and-route-checks.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':
    main()
