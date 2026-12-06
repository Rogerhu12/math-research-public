"""Read both sides of the genuine interior-hull and opposed-sphere window before fitting a collar."""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist


def polar(cut, nr, nu):
    radial = np.linspace(0.0, cut, nr)
    angle = 2*np.pi*np.arange(nu)/nu
    z = (radial[:, None]*np.exp(1j*angle)).ravel()
    h = z-np.conj(z)**3/3
    p = np.column_stack((h.real, h.imag, (z*z).real))
    n = np.column_stack((-2*z.real, 2*z.imag, 1-abs(z)**2))/(1+abs(z)**2)[:, None]
    return p,n


def meridian(cut, r, orient, nr, nu):
    p,n = polar(cut,nr,nu)
    return {i:p+i*r*orient*n for i in (-1,0,1)}


def rotated(p, psi):
    c,s = np.cos(psi),np.sin(psi)
    return p[:,:2]@np.array([[c,s],[-s,c]])


def limits(a, b, psi, radius, lower, swing=0.0):
    bx = rotated(b,psi)
    if swing:
        br=np.linalg.norm(bx,axis=1)
        angles=np.arctan2(bx[:,1],bx[:,0])
    worst = -np.inf if lower else np.inf
    arg = None
    for i in range(0,len(a),120):
        aa = a[i:i+120]
        if swing:
            ar=np.linalg.norm(aa[:,:2],axis=1)
            da=angles[None,:]-np.arctan2(aa[:,1],aa[:,0])[:,None]
            theta=np.maximum(np.abs((da+np.pi)%(2*np.pi)-np.pi)-swing,0)
            dh=(ar[:,None]-br)**2+4*(ar[:,None]*br)*np.sin(theta/2)**2
        else:
            dh=cdist(aa[:,:2],bx,'sqeuclidean')
        disc = radius**2-dh
        if not lower and disc.min() < 0:
            return -100.0, None
        z = (np.sqrt(np.maximum(disc,0))-aa[:,2,None]-b[:,2])*.5
        if lower:
            z[disc<=0] = -np.inf
            j = np.unravel_index(np.argmax(z),z.shape)
            if z[j]>worst:
                worst = z[j];arg=[i+int(j[0]),int(j[1])]
        else:
            j = np.unravel_index(np.argmin(z),z.shape)
            if z[j]<worst:
                worst = z[j];arg=[i+int(j[0]),int(j[1])]
    return float(worst),arg


def waist_window(P,r,height):
    # The true waist is an outer circle at z=0 with outward horizontal normal.
    radial={i:np.linalg.norm(a[:,:2],axis=1) for i,a in P.items()}
    z={i:height+a[:,2] for i,a in P.items()}
    hi=5*r
    for i in (-1,0):
        for j in (-1,0):
            rest=((10+i+j)*r)**2-z[i]**2
            if np.any(rest<0):return r,-100.
            hi=min(hi,float(np.min(np.sqrt(rest)-radial[i]-j*r)))
    if hi<=r:return r,hi
    left=[];right=[]
    for i,j,k in ((0,-1,1),(0,1,1),(-1,0,1),(1,0,1),(-1,1,2),(1,-1,2)):
        rest=(k*r)**2-z[i]**2
        good=rest>0
        if np.any(good):
            reach=np.sqrt(rest[good])
            center=radial[i][good]-j*r
            left.extend(center-reach)
            right.extend(center+reach)
    if not left:return r,hi
    left=np.clip(np.asarray(left),r,hi);right=np.clip(np.asarray(right),r,hi)
    order=np.argsort(left)
    left=np.r_[left[order],hi]
    right=np.maximum.accumulate(np.r_[r,right[order]])
    widths=left-right
    k=np.argmax(widths)
    return float(right[k]),float(left[k])


def window(P, q, r, psi, swing, retain):
    # The lower disk is the vertical reflection of a rotated upper disk.
    # Its radial and angular labels remain those of that actual disk.
    lows=[]; highs=[]
    lows.append([q*q+r*(1-q*q)/(1+q*q),0,0,psi,None])
    for i,j,k in ((0,-1,1),(0,1,1),(-1,0,1),(1,0,1),(-1,1,2),(1,-1,2)):
        v,ids=limits(P[i],P[j],psi,k*r,True,swing)
        lows.append([v,i,j,psi,ids])
    for i,j,k in ((0,0,10),(-1,-1,8),(0,-1,9),(-1,0,9)):
        x,ids=limits(P[i],P[j],psi,k*r,False)
        highs.append([x,i,j,psi,ids])
    lo=max(lows,key=lambda a:a[0])
    hi=min(highs,key=lambda a:a[0])
    within=10*r
    for i,j,cost in ((0,0,0),(-1,-1,2),(0,-1,1)):
        x=P[i];y=P[j]
        current=0.
        for off in range(0,len(x),200):
            current=max(current,float(cdist(x[off:off+200],y).max()))
        within=min(within,10*r-(current+cost*r))
    best=None
    for frac in np.linspace(0,1,25)[1:-1]:
        H=(1-frac)*lo[0]+frac*hi[0]
        wlo,whi=waist_window(P,r,H)
        score=min(H-lo[0],hi[0]-H,(whi-wlo)/2,within)
        if best is None or score>best[0]:best=(score,H,wlo,whi)
    width,H,wlo,whi=best
    row=dict(H=H,waist_lo=wlo,waist_hi=whi,waist=(wlo+whi)/2,q=q,r=r,psi=psi,swing=swing,Hlo=lo[0],Hhi=hi[0],width=width,
             half_time_mark=2*q*q,required_mark=3*r,within_margin=within,low_worst=lo,high_worst=hi)
    if retain:row.update(low_all=lows,high_all=highs)
    return row


def main(cfg,out):
    coarse=[]
    for q,r in itertools.product(cfg['q'],cfg['r']):
        if q*q*(1+np.cos(cfg['swing'])**2)<=3*r+.003:continue
        for orient in cfg['orientations']:
            p=meridian(q,r,orient,*cfg['coarse'])
            for psi in cfg['angles']:
                row=window(p,q,r,psi,cfg['swing'],False)
                row['orientation']=orient
                coarse.append(row)
    coarse.sort(key=lambda a:-a['width'])
    (out/'coarse.json').write_text(json.dumps(coarse))
    print('ALL_REAL_WINDOWS',len(coarse),flush=True)
    roster=coarse[:cfg['kept']]
    # Retain both possible global cap orientations as distinct physical tests.
    for orient in cfg['orientations']:
        z=next((a for a in coarse if a['orientation']==orient),None)
        if z is not None and z not in roster:roster.append(z)
    checked=[]
    for i,row in enumerate(roster):
        q,r,sign=row['q'],row['r'],row['orientation']
        p=meridian(q,r,sign,*cfg['held'])
        v=window(p,q,r,row['psi'],cfg['swing'],True)
        v['orientation']=sign
        np.savez_compressed(out/f'polar_pair_{i:02d}.npz',inner=p[-1],source=p[0],outer=p[1],
                            radial_nodes=np.linspace(0,q,cfg['held'][0]),
                            angle_nodes=np.arange(cfg['held'][1])*2*np.pi/cfg['held'][1],r=r,q=q)
        checked.append(v)
        print('ACTUAL_DISK_PAIR',json.dumps(v),flush=True)
        (out/'continuation.json').write_text(json.dumps(checked,indent=2))


if __name__=='__main__':
    config=json.loads(Path(sys.argv[1]).read_text())
    folder=Path(sys.argv[2]);folder.mkdir(parents=True,exist_ok=True)
    main(config,folder)
