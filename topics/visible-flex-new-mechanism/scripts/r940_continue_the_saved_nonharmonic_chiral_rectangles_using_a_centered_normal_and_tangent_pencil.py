"""Resume the actual saved physical rectangles, retaining all previously closed leaves."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import r940_cover_the_actual_nonharmonic_chiral_world_by_its_full_directed_polar_and_waist_jets as s

P=s.P
R=s.R


class Primitive(s.Primitive):
    def waist(self,u,mid,second):
        index=max(0,min(self.n-1,int(mid*self.n)))
        at=P*index/self.n
        d=u-at
        T=s.angle_at(at,index>=self.n//2)[0]
        # The integral from the exact cached address uses the tangent jet.
        # The derivative of T has norm k <= 21/5.
        error=s.arb(0,(R(21,10)*abs(d)**2).upper())
        return tuple(x-h/2+d*t+error for x,h,t in zip(self.left[index],self.half,T))


def scaled(B,v):
    return B*s.Ball(v[:,None],0)


def dot(a,b):
    return (a*b).lastsum()


def verify(f):
    x,u,v,uu,uv,vv=[f.pick(slice(None),i,slice(None)) for i in range(6)]
    central=np.cross(u.m,v.m)
    length=np.linalg.norm(central,axis=1)
    n0=central/np.maximum(length,1e-90)[:,None]
    # Use each stored n0 as an exact binary direction, divided by its true norm.
    nlen=np.linalg.norm(n0,axis=1)
    nh=s.Ball(n0/np.maximum(nlen,1e-90)[:,None],np.full(n0.shape,5e-14))
    # Estimate sigma_min of the central tangent plane from determinant/trace,
    # since sigma_min >= |U x V| / sqrt(|U|^2+|V|^2).
    fro=np.sqrt(np.sum(u.m*u.m+v.m*v.m,axis=1))
    roundoff=2e-13*(1+fro**2)
    sigma=(length-roundoff)/np.maximum(fro*(1+2e-14),1e-90)
    e=np.sqrt(np.sum(u.e*u.e+v.e*v.e,axis=1))*(1+2e-14)+1e-60
    a=dot(u,nh);b=dot(v,nh)
    eps=np.hypot(abs(a.m)+a.e,abs(b.m)+b.e)*(1+2e-14)+1e-60
    slope=eps/np.maximum(sigma-e-1e-14,1e-90)
    valid=(sigma>e+1e-14)&(slope<.8)&(nlen>.9)
    # True normal has positive dot with nh on valid leaves: the oriented
    # horizontal projection stays invertible along the central homotopy.
    # If central computed n0 has a last-bit tangent component, it is covered
    # by roundoff both in the projected smallest singular value and in eps.
    gap=1.42*slope+5e-13
    def normal(Z):
        normal0=dot(Z,nh)
        T=Z-nh*s.Ball(normal0.m[:,None],normal0.e[:,None])
        tupper=np.linalg.norm(abs(T.m)+T.e,axis=1)*(1+2e-14)
        error=gap*tupper+.5*gap**2*(abs(normal0.m)+normal0.e)
        return s.Ball(normal0.m,normal0.e+(1+2e-13)*error+1e-60)
    radius=s.Ball(.284,1e-15)
    a0,b0,c0=dot(u,u),dot(u,v),dot(v,v)
    aa,ab,ac=normal(uu),normal(uv),normal(vv)
    zone=[(s.Ball(1.42,1e-15)*s.Ball(1.42,1e-15)-dot(x,x)).lower(),(normal(x)-radius).lower()]
    for sign in (-1,1):
        r=radius*sign;q=a0+r*aa;w=b0+r*ab;t=c0+r*ac
        # Rotate by a numerical central eigendirection. The actual binary
        # 2x2 matrix has positive determinant cos^2+sin^2, which is enough.
        theta=.5*np.arctan2(2*w.m,q.m-t.m)
        c=np.cos(theta);h=np.sin(theta)
        cs=s.Ball(c);sn=s.Ball(h)
        v0=scaled(u,c)+scaled(v,h);v1=scaled(v,c)-scaled(u,h)
        c2=cs*cs;h2=sn*sn;ch=cs*sn
        def times(Z,B):return Z*s.Ball(B.m[:,None],B.e[:,None])
        s0=times(uu,c2)+times(uv,2*ch)+times(vv,h2)
        s1=times(uu,h2)-times(uv,2*ch)+times(vv,c2)
        sx=times(vv-uu,ch)+times(uv,c2-h2)
        q0=dot(v0,v0)+r*normal(s0);q1=dot(v1,v1)+r*normal(s1)
        mix=dot(v0,v1)+r*normal(sx)
        zone.extend((q0.lower(),(q0*q1-mix*mix).lower()))
    lower=np.stack(zone,axis=1)
    ok=valid&(np.min(lower,axis=1)>0)
    return ok,lower


def run(cfg,chart,parent,old,shard,out):
    fi=next(Path(parent).rglob("installed-nonharmonic-physical-cap.npz"))
    h=hashlib.sha256(fi.read_bytes()).hexdigest()
    if h!=cfg["previous_seed_sha"]:raise ValueError("physical seed hash differs")
    fr=next(Path(old).rglob("true-unresolved-rectangles.npz"))
    previous=np.load(fr)["level_i_j"]
    initial=previous[previous[:,1]%cfg["partitions"]==shard]
    pending={int(l):initial[initial[:,0]==l,1:] for l in np.unique(initial[:,0])}
    mode=s.ModeBank(np.load(fi),cfg);mass=s.Mass(cfg["profile_blocks"]);prim=Primitive(cfg["waist_blocks"])
    end=R(7,8) if chart=="pole" else R(3,4)
    done=[];covered=0;visits=0;minimum=np.full(6,np.inf)
    for level in range(min(pending),cfg["last_level"]+1):
        ids=pending.pop(level,np.empty((0,2),dtype=int));den=2**level
        todo=min(len(ids),max(0,cfg["budget"]-visits));failed=[]
        rc={};ac={}
        for st in range(0,todo,cfg["local_batch"]):
            foot=ids[st:min(todo,st+cfg["local_batch"])]
            for i in np.unique(foot[:,0]):
                i=int(i)
                if i not in rc:
                    rc[i]=mode.radial(end*s.H(R(i,den),R(i+1,den)),chart,mass)
            for j in np.unique(foot[:,1]):
                j=int(j)
                if j not in ac:ac[j]=mode.angular(P*s.H(R(j,den),R(j+1,den)),(j+.5)/den,j>=den//2,prim)
            F=s.contract(s.stack_blocks([rc[i] for i in foot[:,0]]),s.stack_blocks([ac[j] for j in foot[:,1]]))
            ok,v=verify(F)
            # Retain both sufficient proofs. Their margins are in different
            # comparison frames, so the lower bounds are recorded per winner.
            if not ok.all():
                okold,vold=s.lower_geometry(F)
                other=(~ok)&okold
                v[other]=vold[other];ok |= okold
            if ok.any():minimum=np.minimum(minimum,v[ok].min(axis=0))
            covered+=int(ok.sum());visits+=len(foot)
            failed.extend(foot[~ok].tolist())
        done.extend((level,int(i),int(j)) for i,j in ids[todo:])
        if level<cfg["last_level"] and visits<cfg["budget"] and len(failed):
            nextlevel=(2*np.asarray(failed,dtype=int)[:,None,:]+np.array([[0,0],[0,1],[1,0],[1,1]])).reshape(-1,2)
            pending[level+1]=np.vstack((pending.get(level+1,np.empty((0,2),int)),nextlevel))
        else:done.extend((level,i,j) for i,j in failed)
        print(json.dumps({"level":level,"visits":visits,"certified":covered,"unresolved_visited":len(failed)}),flush=True)
        if not pending:break
    for lv,arr in pending.items():done.extend((lv,int(i),int(j)) for i,j in arr)
    rem=np.asarray(done,dtype=np.int32).reshape(-1,3)
    report={"chart":chart,"slice":shard,"input_sha":h,"restored":len(initial),"visited":visits,
            "new_proved":covered,"remaining":len(rem),"minimum":minimum.tolist() if covered else []}
    np.savez_compressed(out/"remaining-continuous-rectangles.npz",level_i_j=rem)
    (out/"resumed-physical-chiral-cover.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    run(cfg,sys.argv[4],sys.argv[2],sys.argv[5],int(sys.argv[6]),out)
