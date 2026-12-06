"""Place one physical embedded negative-curvature annulus and both genuine hard caps."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree

from r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles import S


def projected(P,horizontal):
    if horizontal:
        return np.column_stack([np.hypot(P[:,0],P[:,1]),P[:,2]])
    return np.column_stack([P[:,0]-.32,np.hypot(P[:,1],P[:,2]-3.04)])


def profile_set(profile):
    x,r,nx,nr=profile
    return tuple(cKDTree(np.column_stack((x+s*nx,abs(r+s*nr)))) for s in (0,-1,1))


def outer_set(profile):
    r,z,nr,nz=profile
    return tuple(cKDTree(np.column_stack((abs(r+s*nr),z+s*nz))) for s in (0,-1,1))


def points_and_normals(R0,qlo,qhi,nz,na):
    m=6;B=2*m-1
    q=np.linspace(qlo,qhi,nz)
    t=(1-q)/(B+q)
    rho=t**(1/(2*m))
    rho0=(1/B)**(1/(2*m))
    c=2*R0*rho0/(1+1/B)
    A=(c/(2*rho))[:,None]
    tau=t[:,None]
    a=2*np.pi*np.arange(na)/na
    Y=-(A*np.exp(1j*a)+A*tau/B*np.exp(1j*B*a))
    Z=c/(m-1)*rho[:,None]**(m-1)*np.cos((m-1)*a)
    Nh=2*np.sqrt(tau)/(1+tau)*np.exp(1j*m*a)
    Nz=np.broadcast_to((tau-1)/(1+tau),Y.shape)
    X=np.stack((Y.real,Y.imag,Z),axis=-1).reshape(-1,3)
    N=np.stack((Nh.real,Nh.imag,Nz),axis=-1).reshape(-1,3)
    return X,N,c,rho,q


def placed(X,N,v):
    dx,dz,tilt,theta=v
    ca,sa=np.cos(theta),np.sin(theta)
    cb,sb=np.cos(tilt),np.sin(tilt)
    # First rotate about z, then about y. Reflect z if requested by the separate pose search.
    Q=np.array([[cb*ca,-cb*sa,sb],[sa,ca,0.],[-sb*ca,sb*sa,cb]])
    return X@Q.T+np.array([dx,0.,dz]),N@Q.T


def checks(P,N,It,Ot):
    out=[]
    for trees,side in ((It,False),(Ot,True)):
        R=projected(P,side)
        for i,s in enumerate((-1,1),1):
            out.extend([float(trees[i].query(R)[0].min()-1),
                        float(trees[0].query(projected(P+s*N,side))[0].min()-1)])
    return np.asarray(out)


def cap_cross(I,O):
    x,r,nx,nr=I
    ca=np.cos(np.linspace(0,np.pi,129));sa=np.sin(np.linspace(0,np.pi,129))
    def cloud(x,r):
        return np.stack(np.broadcast_arrays((x+.32)[:,None],r[:,None]*sa,
                                             3.04-r[:,None]*ca),axis=-1).reshape(-1,3)
    T=outer_set(O)
    P=cloud(x,r)
    out=[]
    for i,sg in enumerate((-1,1),1):
        out.extend([float(T[i].query(projected(P,True))[0].min()-1),
                    float(T[0].query(projected(cloud(x+sg*nx,r+sg*nr),True))[0].min()-1)])
    return out


def wide_outer(O,b):
    q=O.copy()
    half=(O.shape[1]-1)//2
    shift=np.r_[np.ones(half+1),1.-np.arange(1,half+1)/half]
    q[0]+=shift*(b-3.65)
    return q


def baseline(I,O):
    # All initial inner meridian points at the original horizontal pose, and the exact half-turn.
    x,r,_,_=I
    a=np.linspace(0,np.pi,129)
    q=np.hypot((x+.32)[:,None],r[:,None]*np.sin(a))
    z=3.04-r[:,None]*np.cos(a)
    rr,zz,_,_=O
    di=0.
    for ro,zo in zip(rr,zz):
        di=max(di,np.max((q+ro)**2+(z-zo)**2))
    do=np.max((rr[:,None]+rr)**2+(zz[:,None]-zz)**2)
    ds=np.max((x[:,None]-x)**2+(r[:,None]+r)**2)
    h0=np.hypot((x+.32)[:,None]-rr,(3.04-r)[:,None]-zz)
    h1=np.hypot(-(x+.32)[:,None]-rr,(3.04+r)[:,None]-zz)
    mark=np.unravel_index(np.argmax(abs(h0-h1)),h0.shape)
    return float(np.sqrt(max(di,do,ds))),float(abs(h0-h1)[mark]/2),list(map(int,mark))


def diam_three(P,I,O):
    xi,ri,*_=I
    ro,zo,*_=O
    p0=projected(P,False);p1=projected(P,True)
    hi=0.
    for v in np.array_split(np.arange(len(P)),max(1,len(P)//1000)):
        h=(p0[v,0,None]-xi)**2+(p0[v,1,None]+ri)**2
        k=(p1[v,0,None]+ro)**2+(p1[v,1,None]-zo)**2
        hi=max(hi,h.max(),k.max())
    return float(np.sqrt(hi))


def cut_profile(I,n):
    ix=np.unique(np.r_[np.arange(0,I.shape[1],n),I.shape[1]-1])
    return I[:,ix]


def main(cfg,out):
    saved=np.load(cfg['input'])
    I=saved['inner']/float(saved['scale'])
    Old=saved['outer']/float(saved['scale'])
    # The exact radii and z of the symmetric rim donor are unchanged; the rolled outer radius moves.
    outer={b:wide_outer(Old,b) for b in cfg['openings']}
    baselines={}
    for b,O in outer.items():
        B=list(baseline(cut_profile(I,3),cut_profile(O,3)))
        B.append(cap_cross(cut_profile(I,4),cut_profile(O,3)))
        baselines[b]=B
        print('NEW_TWO_CAP_BASELINE',b,json.dumps(B),flush=True)
    out.mkdir(exist_ok=True,parents=True)
    (out/'continuation.json').write_text(json.dumps(dict(baselines=baselines,placements=[])))
    rows=[]
    for R0,qhi in cfg['returns']:
        for b,fullO in outer.items():
            hb,mark,idx,hard_cross=baselines[b]
            if hb>cfg['pre_diameter'] or mark<cfg['pre_mark'] or min(hard_cross)<-.012:
                continue
            workI,workO=cut_profile(I,6),cut_profile(fullO,6)
            it,ot=profile_set(workI),outer_set(workO)
            X,N,c,rho,q=points_and_normals(R0,cfg['q_start'],qhi,5,48)
            def score(v):
                P,U=placed(X,N,v)
                # A fixed enclosing ball supplies a cheap bounded penalty only in the search.
                clearance=checks(P,U,it,ot).min()
                D=diam_three(P,workI[:,::2],workO[:,::2])
                return max(-clearance,(D-9.982)*2)
            coarse=[]
            for dx in cfg['x']:
                for dz in cfg['z']:
                    for ry in cfg['tilts']:
                        for rz in cfg['angles']:
                            v=np.array([dx,dz,ry,rz])
                            coarse.append((score(v),v))
            coarse.sort(key=lambda a:a[0])
            starts=[coarse[0]]
            for pair in coarse[1:]:
                if all(np.linalg.norm(pair[1]-a[1])>.4 for a in starts):
                    starts.append(pair)
                if len(starts)>=cfg['searches']:break
            cand=[]
            for val,v in starts:
                opt=minimize(score,v,method='Powell',bounds=cfg['bounds'],
                             options=dict(maxiter=14,maxfev=420,xtol=.002,ftol=.001))
                cand.extend([(val,v),(score(opt.x),opt.x)])
            v=min(cand,key=lambda e:e[0])[1]
            hx,hn,c,rho,q=points_and_normals(R0,cfg['q_start'],qhi,13,193)
            P,U=placed(hx,hn,v)
            chk=checks(P,U,profile_set(I),outer_set(fullO))
            d=diam_three(P,I,fullO)
            rmat=c*(1+rho**12)/(2*rho)
            row=dict(R0=R0,q_end=qhi,b=b,pose=v.tolist(),measured_cross_eight=chk.tolist(),initial_two_cap_four_cross=hard_cross,
                     measured_three_diameter=max(hb,d),old_two_diameter=hb,
                     measured_marked_lower=mark,mark_indices=idx,radial_metric_ends=rmat[[0,-1]].tolist(),
                     exact_principal_upper=float(np.sqrt(11)/R0),world_points=len(P),
                     outer_cap_diameter_includes_new_radius=True,
                     searches=len(starts),measured_all_phase_set_geometry=True)
            rows.append(row)
            np.savez_compressed(out/f'three-pieces-{R0}-{qhi}-{b}.npz',
                                material_q=q,material_rho=rho,world=P,normal=U,pose=v,c=c,
                                hard_inner=I,hard_outer=fullO,old_exact_xy_scale=saved['scale'])
            print('NEW_THREE_PIECE_PLACEMENT',json.dumps(row),flush=True)
            (out/'continuation.json').write_text(json.dumps(dict(baselines=baselines,placements=rows),indent=2))
    if not rows:print('All new outer geometries exceeded a preliminary diameter or marked threshold.',flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
