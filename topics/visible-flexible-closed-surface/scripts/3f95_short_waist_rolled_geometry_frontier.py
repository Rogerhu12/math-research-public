"""Refine only the failed spatial cells of a literal two-band rolled-waist tube."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


G=module('3f95_short_waist_rolled_band_cover')
U,S,I,T,E,rat=G.U,G.S,G.I,G.T,G.E,G.rat
PRIOR_SOURCE='5a122959f9f763fd92ad5daa80bafee786b1fbff4f03dc9aabe4c17344eeea20'
signs=np.array([1,1,-1,1,-1,1,1])
combine=lambda x,y:np.minimum(signs*x,signs*y)*signs


def intersect(a,b):
    lo=np.maximum(a.l,b.l);hi=np.minimum(a.h,b.h)
    assert np.all(lo<=hi)
    return I(lo,hi)


def values(jets,base,orientation):
    P,V,U1,A,B,C=jets
    N=U.scales(orientation,S.cross(V,U1))
    area=S.norm2(N).sqrt()
    assert np.all(area.l>0)
    n=[x/area for x in N]
    e,f,g=S.norm2(V),S.dot(V,U1),S.norm2(U1)
    center=lambda xs:np.stack([(a.l+a.h)*.5 for a in xs],axis=-1)
    dot=lambda v,w:np.sum(v*w,axis=-1)
    vc,uc=center(V),center(U1)
    ev,fv,gv=dot(vc,vc),dot(vc,uc),dot(uc,uc)
    dt=ev*gv-fv*fv
    assert np.all(dt>0)
    def second(H):
        h=center(H);rh,rt=dot(h,vc),dot(h,uc)
        a=I((gv*rh-fv*rt)/dt);b=I((ev*rt-fv*rh)/dt)
        cut=[q-a*v-b*u for q,v,u in zip(H,V,U1)]
        return intersect(S.dot(n,H),S.dot(n,cut))
    l,m,k=map(second,(A,B,C))
    bound=rat(Q(100,37));margin=np.full_like(e.l,1e10)
    for sgn in (-1,1):
        aa=bound*e+sgn*l;bb=bound*f+sgn*m;dd=bound*g+sgn*k
        margin=np.minimum.reduce([margin,aa.l,dd.l,(aa*dd-bb.square()).l])
    rho=S.norm2(P[:2]).sqrt()
    assert np.all(rho.l>rat(Q(37,100)).h)
    support=S.dot(P,n)-rat(S.axis)*S.dot(P[:2],n[:2])/rho
    offset=rat(S.axis)*(P[0]*n[1]-P[1]*n[0]).square()/S.powi(rho-rat(Q(37,100)),3)
    P0=[I(np.minimum(a.l,b.l),np.maximum(a.h,b.h)) for a,b in zip(base[0],P)]
    rho0=S.norm2(P0[:2]).sqrt()
    core=(rho0-rat(S.axis)).square()+P0[2].square()
    return np.stack(np.broadcast_arrays(margin,support.l,offset.h,rho.l,S.norm2(P).h,rho0.l,core.l),axis=-1).reshape(-1,7)


def ranges(flag,ids):
    bad=np.asarray(ids)[flag]
    if len(bad)==0:return []
    splits=np.flatnonzero(np.diff(bad)!=1)+1
    return [[int(x[0]),int(x[-1])+1] for x in np.split(bad,splits)]


def main(o):
    source=G.sha(__file__)
    deps=[G.sha(x.__file__) for x in (T,U,E,U.B,S)]+[G.sha(G.__file__)]
    assert deps[-1]==PRIOR_SOURCE
    with np.load(o.field,allow_pickle=False) as f:
        c,ks,n=f['c'],f['ks'],int(f['spans'])
        assert str(f['physics'])==E.expected and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial'])=='clamped-two-bands' and int(f['equator_multiplicity'])==3
    expect=dict(seed=G.sha(o.seed),archive=G.sha(o.field),coeff=hashlib.sha256(c.tobytes()).hexdigest(),arc=o.arc,sources=deps)
    old=json.loads(o.prior.read_text())
    assert old['identity']==expect and old['total_width']=='13/5' and np.isfinite(old['paid']).all()
    ang=o.angles
    if 'angular_frontier' in old:
        assert old['consumer']==source and old['ang']<=ang and ang%old['ang']==0
        ratio=ang//old['ang']
        rows=[(j,x,y,[(i*ratio,k*ratio) for i,k in rr]) for j,a,b,rr in old['angular_frontier']
              for x,y in [(Q(a),(Q(a)+Q(b))/2),((Q(a)+Q(b))/2,Q(b))]]
    else:
        assert old['field']==E.expected and old['sectors']==1 and old['sector']==0
        rows=[(j,Q(a),Q(b),[(0,ang)]) for j,a,b in old['unresolved']]
    expected_mass=sum(((b-a)*sum(right-left for left,right in rr)/ang for _,a,b,rr in rows),Q(0))
    oldpaid=Q(old['paid_width'])
    assert oldpaid+expected_mass==Q(13,5)
    assert ang%6==0
    data=c.reshape(2,n+1,1+2*len(ks),3)
    bands=[G.Band(z,n,ks,G.NativeArc(outer,o.arc)) for z,outer in zip(data,(True,False))]
    A=G.angles(ang,ks);L,R,co,si=E.read_edges(o.seed,ang);root=S.F.Bound()
    remaining=[];unpaid=Q(0);tested=Q(0);paid=np.array(old['paid']);cells=0
    for kind,a,b,rr in rows:
        assert 0<=a<b<=1 and all(0<=lo<hi<=ang for lo,hi in rr) and all(rr[i][1]<=rr[i+1][0] for i in range(len(rr)-1))
        ids=np.concatenate([np.arange(i,j) for i,j in rr])
        if not len(ids):continue
        cells+=len(ids);tested+=(b-a)*len(ids)/ang
        v,native=U.radial_root([(a,b)],kind,root,b<=S.d)
        outer=kind=='outer' or (kind=='flat' and a>=(U.rb-1)*Q(25,3))
        assert kind!='flat' or b<=U.cut or a>=(U.rb-1)*Q(25,3)
        band=bands[int(not outer)]
        phi=A[0][ids],A[1][ids],[p[:,ids] for p in A[2]]
        corr=[]
        for upper in (True,False):
            jets=T.jets(band.factors(kind,upper,(a,b),native,outer),phi)
            corr.append(jets if upper else [(x,y,-z) for x,y,z in jets])
        raw,rv,rvv=native[:3]
        coeff=U.B.coeff(kind,v,native,(b<=Q(21,100),kind=='outer' and a>=Q(706,1000) and b<=Q(906,1000)))
        aux=U.B.physical(coeff,co[ids],si[ids])
        bases=[]
        if raw.l<=rat(U.inside).h or raw.h>=rat(U.outside).l:bases.append(aux)
        for edge,end,tab in ((U.r0,U.inside,L),(U.rb,U.outside,R)):
            z=(raw-rat(edge))*rat(1/(end-edge))
            if np.all(z.h<0) or np.all(z.l>1):continue
            h=U.hermite(I(np.maximum(0,z.l),np.minimum(1,z.h)),end-edge)
            def deriv(i,j):return [sum((h[i][m]*tab[m][j][k][ids] for m in range(3)),I(0)) for k in range(3)]
            P,Pr,Pu,Prr,Pru,Puu=[deriv(i,j) for i,j in U.ords]
            X=[U.add(q,z) for q,z in zip(aux,(P,U.scales(rv,Pr),Pu,U.add(U.scales(rv.square(),Prr),U.scales(rvv,Pr)),U.scales(rv,Pru),Puu))]
            if kind=='flat' and b>=Q(7,120) and a<=Q(13,120):
                for i,error in enumerate(U.footprint(v,a,b)):X[i][2]=X[i][2]+error
            bases.append(X)
        assert bases
        bounds=np.array([1e20,1e20,0.,1e20,0.,1e20,1e20])
        for X in bases:
            for Z in corr:
                total=[U.add(x,z) for x,z in zip(X,Z)]
                bounds=combine(bounds,values(total,X,-1 if kind=='inner' else 1))
        ok=((bounds[:,0]>0)&(bounds[:,1]>.370000000001)&(bounds[:,2]<1)&(bounds[:,3]>.370000000001)
            &(bounds[:,4]<3.42249999)&(bounds[:,5]>.370000000001)&(bounds[:,6]>0))
        if np.any(ok):paid=combine(paid,np.min(bounds[ok]*signs,axis=0)*signs)
        need=ranges(~ok,ids)
        if need:
            remaining.append([kind,str(a),str(b),need])
            unpaid+=(b-a)*sum(k-i for i,k in need)/ang
    assert expected_mass==tested and 0<=unpaid<=tested and np.isfinite(paid).all()
    out=dict(identity=expect,consumer=source,parent_receipt=G.sha(o.prior),total_width='13/5',paid_width=str(oldpaid+tested-unpaid),
             paid=paid.tolist(),ang=ang,angular_frontier=remaining,actual_cells=cells,complete=not remaining)
    o.out.write_text(json.dumps(out)+'\n')
    print(json.dumps(dict(cells=cells,rows=len(rows),unpaid_rows=len(remaining),unpaid_mass=str(unpaid),paid=paid.tolist())),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','prior','out'):p.add_argument(name,type=Path)
    p.add_argument('--angles',type=int,required=True);p.add_argument('--arc',type=int,default=32768)
    main(p.parse_args())
