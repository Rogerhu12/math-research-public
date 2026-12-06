"""Produce outward arbitrary-position motion budgets for the exact three initial edge Grams (no frozen upper or exterior points)."""
import importlib
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

base=importlib.import_module('r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles')
rat=base.binary


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),arb(0))


def diff(a,b):
    return [x-y for x,y in zip(a,b)]


def sqr(A):
    d,P=np.linalg.eigh(A)
    if np.min(d)<=0:raise ValueError('nonpositive two-edge Gram')
    return (P*np.sqrt(d))@P.T


def det(H):
    return H[0,0]*H[1,1]-H[0,1]*H[1,0]


def inverse(H):
    d=det(H)
    if not (d>0 and H[0,0]>0):raise ValueError('failed positive rational dual')
    return np.array([[H[1,1]/d,-H[0,1]/d],[-H[1,0]/d,H[0,0]/d]],dtype=object)


def lower(a):
    import math
    return math.nextafter(float(a.lower()),-math.inf)


def upper(a):
    import math
    return math.nextafter(float(a.upper()),math.inf)


def main(cfg,old,out):
    ctx.prec=110;out.mkdir(parents=True,exist_ok=True)
    data=json.loads(next(old.rglob('directed.json')).read_text())
    n=cfg['stations'];q=arb(1)/128
    A,B,_,Lq=base.turn(arb.pi()/2,n,cfg['quadrature']);U,V,_,Lo=base.turn(arb.pi(),n,cfg['quadrature'])
    X,Y,_,Lf=base.turn(arb.pi()/2-q.atan(),n,cfg['quadrature'])
    rn,R,rf,ro=map(rat,[1.025,2.085,1.019,1.035]);xe=R*B[-1];a=rn*B[-1]
    zf=rf*(q*X[-1]+Y[-1])/(1+q*q).sqrt()
    yaw=rat(2.38);cy=yaw.cos();sy=yaw.sin();dz=rat(-.96)
    rows=[]
    for row in data:
        case=str(row['index']);b,offset=map(rat,cfg['shells'][case])
        H=rat(row['tail_height'][0]).union(rat(row['tail_height'][1]))+zf+rat(row['L'])+xe
        c=(1+q*q).sqrt();fa=[(x-q*y)/c for x,y in zip(X,Y)];r1=a+rf*fa[-1];r0=r1*(arb(1)/4).exp()
        def mean_curve(v,L):
            error=arb(-1).union(arb(1))*L/(2*n)
            return sum(v[j].union(v[j+1])+error for j in range(n))/n
        tail=((r0*r0-r1*r1)/2)*(arb(1).union((1+(arb(1)/64)**2).sqrt()))
        area=b*b-r0*r0/2+ro*Lo*(b+ro*mean_curve(U,Lo))+tail
        area+=rf*Lf*(r1-rf*mean_curve(fa,Lf))+a*(rat(row['L'])+rat(row['horizontal'])+R*Lq)
        area+=rn*Lq*(a-rn*mean_curve(B,Lq))
        fraction=-a*dz/area
        sc=1/(1-fraction).sqrt()
        def point(i,last):
            nr,j=divmod(i,144);ang=2*arb.pi()*j/144
            if nr<53:
                h=nr*n//52
                return [offset+(b+ro*U[h])*ang.cos(),(b+ro*U[h])*ang.sin(),-ro*V[h]]
            v=nr-53
            h=0 if v==0 else (v-1)*n//52
            ax=xe if v==0 else xe+rat(row['horizontal'])+rn*A[h];rr=a-rn*B[h]
            pt=[ax,rr*ang.sin(),H-rr*ang.cos()]
            if last:pt=[cy*pt[0]+sy*pt[1],-sy*pt[0]+cy*pt[1],pt[2]+dz]
            return pt
        code=[(j,w) for j,w in zip(row['weight_indices'],row['integer_weights']) if w>0]
        if len(code)!=3 or sum(w for _,w in code)!=2**36:raise ValueError('wrong finite witness')
        labels=[j for j,_ in code];ww=[arb(w)/2**36 for _,w in code]
        edges=[]
        for t in (False,True):
            pts=[point(j,t) for j in labels]
            edges.append([diff(pts[1],pts[0]),diff(pts[2],pts[0])])
        A0,A1=edges
        G=[np.array([[dot(a,b) for b in A] for a in A],dtype=object) for A in edges]
        W=np.array([[int(i==j)*ww[i+1]-ww[i+1]*ww[j+1] for j in range(2)] for i in range(2)],dtype=object)
        mids=lambda v:np.array([[float(x.mid()) for x in row] for row in v])
        g0,g1=map(mids,G);w=mids(W);P=sqr(g1)
        Hf=np.linalg.inv(P)@sqr(P@w@g0@w@P)@np.linalg.inv(P)
        Hf=(Hf+Hf.T)/2;scale=2**cfg['dual_bits']
        ints=np.rint(Hf*scale).astype(np.int64)
        HH=np.array([[arb(int(v))/scale for v in ln] for ln in ints],dtype=object)
        C=W-HH;const=np.trace((W-W@inverse(HH)@W)@G[0])
        co=[C[0,0]+C[0,1],C[1,1]+C[0,1],-C[0,1]]
        chords=[*A1,diff(A1[0],A1[1])]
        current=const+sum(c*dot(u,u) for c,u in zip(co,chords))
        D=rat(row['Dupper']);goal=(3*D/10)**2
        P,Q=[point(j,True) for j in row['pair']];d=diff(P,Q);nu=np.array([float(z.mid()) for z in d])
        nu/=np.linalg.norm(nu);vec=np.rint(nu*2**24).astype(np.int64)
        while sum(int(v)**2 for v in vec)>2**48:
            j=int(np.argmax(abs(vec)));vec[j]-=int(np.sign(vec[j]))
        e=[arb(int(v))/2**24 for v in vec];width=dot(e,d)
        item=dict(case=row['index'],labels=labels,weights=[w for _,w in code],dual_denominator=scale,dual_integers=ints.tolist(),
            signed_quadratic_coefficients=[[lower(c),upper(c)] for c in co],constant=[lower(const),upper(const)],
            true_squared_motion_lower=lower(current),required_squared_upper=upper(goal),squared_room_lower=lower(current-goal),
            actual_procrustes_lower=lower(current.sqrt()),diameter=row['Dupper'],diameter_pair=row['pair'],
            diameter_direction_numerators=vec.tolist(),diameter_direction_denominator=2**24,
            diameter_halfspace_room_lower=lower(width-D),
            target_position_intervals=[[[lower(y),upper(y)] for y in point(j,True)] for j in labels+row['pair']])
        if min(item['squared_room_lower'],item['diameter_halfspace_room_lower'])<=0:raise ValueError(item)
        item['initial_area_interval']=[lower(2*arb.pi()*area),upper(2*arb.pi()*area)]
        item['relative_area_loss_interval']=[lower(fraction),upper(fraction)]
        item['uniform_area_scale_interval']=[lower(sc),upper(sc)]
        scaled=const+sc**2*sum(c*dot(u,u) for c,u in zip(co,chords))
        item['equal_area_motion_room']=[lower(scaled-goal),lower(sc*width-D)]
        item['equal_area_supports_motion']=bool(scaled>goal and sc*width>D)
        rows.append(item);print('FREE_ALL_FIVE_CERTIFIED_MOTION_WITNESSES',json.dumps(item),flush=True)
    (out/'three-rigid-invariant-spatial-motion-budgets.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
