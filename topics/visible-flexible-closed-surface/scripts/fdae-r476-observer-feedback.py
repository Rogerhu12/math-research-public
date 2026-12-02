"""Two-ended physical Cartesian repair of both full elliptic bands on the fixed 53d metric."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack,kron


def inc(names):
    for n in names:
        if Path(__file__).resolve().with_name(n+'.py').is_file():return importlib.import_module(n)
    raise FileNotFoundError(names)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('scripts','native','reference','overlay','warp','warm','out'):ap.add_argument('--'+n,type=Path,required=True)
    ap.add_argument('--allow-warm',required=True);ap.add_argument('--angles',type=int,default=72)
    ap.add_argument('--flat-lines',type=int,default=55);ap.add_argument('--curved-lines',type=int,default=53)
    ap.add_argument('--times',type=int,default=3);ap.add_argument('--rounds',type=int,default=16)
    ap.add_argument('--extra-modes',type=int,nargs='*',default=[9,12])
    ap.add_argument('--cuts',type=int,default=240);ap.add_argument('--coefficient-cap',type=float,default=.0018)
    ap.add_argument('--curvature-cap',type=float,default=2.700);ap.add_argument('--second-trust',type=float,default=.9);ap.add_argument('--guard-weight',type=float,default=.003)
    ap.add_argument('--target-floor',type=float,default=1e-5);ap.add_argument('--gram-cap',type=float,default=.0016);ap.add_argument('--gram-weight',type=float,default=24.)
    ap.add_argument('--sites',type=Path,required=True);ap.add_argument('--atlas',type=Path,required=True);ap.add_argument('--bend-price',type=float,default=.8);ap.add_argument('--max-extra-angles',type=int,default=16)
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    M=inc(['r476_chiral_release','fdae-r476-chiral-release']);tm=inc(['r476_temporal_cartesian','fdae-r476-temporal-cartesian'])
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');A=ax.A;dd=A.dd
    F=ax.CurvedFamily(a.native,a.reference,a.overlay);flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    with np.load(a.warp) as z:w=flat.Warp(int(z['spans']));w.anchor=1/40;wp=z['coeff'];wid=hashlib.sha256(wp.tobytes()).hexdigest()
    with np.load(a.warm) as z:
        pack={k:z[k] for k in z.files};raw=pack['temporal']
        if hashlib.sha256(raw.tobytes()).hexdigest()!=a.allow_warm or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('wrong time field')
        rel=M.Chiral(A,F,int(z['spans']),len(z['ks']));cs=np.stack([rel.phy.unpack(v) for v in raw]);td=len(cs)-1
    chs=(4,1,5,0);ang=np.unique(np.r_[2*np.pi*np.arange(a.angles)/(3*a.angles),2*np.pi*np.array([43/381,86/381,38/127,3/127,67/381,124/381]),np.pi/3,2*np.pi/3])
    known=json.loads(a.sites.read_text());atlas=json.loads(a.atlas.read_text())
    if known['identity']['field']!=a.allow_warm or atlas['field']!=a.allow_warm:raise ValueError('offender sites belong to another field')
    pool=list(known['sites'].values())
    # Keep every radial offender. Its measured worst directions and the
    # separate positive-band atlas additionally enter the generation angles.
    support_angles=[r['theta'] for r in sorted(pool,key=lambda x:-x['value'])[:a.max_extra_angles]]
    for ch in atlas['charts']:
        for q in ch['components']:
            support_angles.extend([2*np.pi*q[k]/q['longitude_denominator'] for k in ('min_K_angular_index','worst_angular_index')])
    ang=np.unique(np.r_[ang,support_angles,2*np.pi*48/387,2*np.pi*47/387])
    ups=np.array([0]+[c for k in a.extra_modes for c in (2*k-1,2*k)])
    if any(k<=0 or k>len(rel.s.ks) for k in a.extra_modes) or len(set(ups))!=len(ups):raise ValueError('angular list must contain distinct native C3 harmonics')
    angular=[rel.phy.angular(ang,k)[:,ups,:] for k in range(3)]
    refU=2*np.pi*np.arange(2*len(F.original.reference[0].ks)+3)/(2*len(F.original.reference[0].ks)+3)
    def coord(j,v):
        if j==4:return (1.02+.1*v-1)/F.m.flat
        if j==1:return (F.m.rf-1.02-.1*v)/F.m.flat
        return v if j==5 else 1-v
    def mark(j,v):
        z=wp[chs.index(j)]
        if j in (4,1):
            cap=(F.real.base.cap-1.02)/.1;t=(v-cap)/(1-cap);live=(t>=0)&(t<=1)
            return v+(1-cap)*(w.b(np.clip(t,0,1))@z)*live
        return v+w.jets(v)[0]@z
    def markprime(j,v):
        z=wp[chs.index(j)]
        if j in (4,1):
            cap=(F.real.base.cap-1.02)/.1;t=(v-cap)/(1-cap)
            return 1+(w.b(np.clip(t,0,1),1)@z)*((t>=0)&(t<=1))
        return 1+w.jets(v)[1]@z
    # The controls include the complete dyadic support footprint of the six
    # independent curvature witnesses, with collars on both sides.
    rr=np.arange(rel.s.nr);center=np.array([np.mean(rel.s.bs.t[i+4:i+9]) for i in rr]);active=np.zeros_like(rr,dtype=bool)
    for j in chs:
        windows=[(.22,.83)] if j in (4,1) else [(0.,.12),(.78,.85)]
        for edges in windows:
            q=A.qpos(rel.s,j,coord(j,mark(j,np.array(edges))))
            active|=(center>=min(q)-.004)&(center<=max(q)+.004)
    active&=~rel.eq;ii=np.flatnonzero(active);nb=len(ii);nm=len(ups);size=nb*nm;unit=1.e-4
    if not nb or not nm:raise ValueError('empty controls')
    record=[]
    def vec(x,y,z):return np.stack((x,y,z),axis=-1)
    def ray(B,p,q):return B[...,0]*p*p+2*B[...,1]*p*q+B[...,2]*q*q
    for j in chs:
        flatj=j in (4,1)
        v=np.unique(np.r_[np.r_[np.linspace(0,1,35),np.linspace(.40,.51,a.flat_lines)] if flatj else np.r_[np.linspace(0,1,65),np.linspace(.011,.039,a.curved_lines),np.linspace(.798,.833,41)],
                          [.3,.46,.47,.472,.474,.475,.49] if flatj else [.003,.0147,.015,.017,.023,.024,.025,.026,.027,.03125,.032,.034,.042,.062,.10]])
        extra=[q['v'] for q in pool if q['chart']==j and 0<=q['v']<=1]
        for ch in atlas['charts']:
            if ch['chart']==j:
                for q in ch['components']:extra+=q['wrong']
        if not flatj:extra+=list(np.linspace(0,.013,30))+list(np.linspace(.018,.026,26))+list(np.linspace(.811,.817,19))
        v=np.unique(np.r_[v,extra])
        x=np.clip(coord(j,v),0,1);y=np.clip(coord(j,mark(j,v)),0,1);ref=F.original._jets(j,x,refU,0.,F.original.reference,False)
        _,V0,U0,A0,M0,H0=np.moveaxis(ref,-2,0)
        avg=lambda x:x.mean(axis=1);E=avg(dd(V0,V0));G=avg(dd(U0,U0));e1=2*avg(dd(V0,A0));g1=2*avg(dd(U0,M0));g2=2*avg(dd(M0,M0)-dd(A0,H0))
        kg=(e1*g1/E+g1**2/G-2*g2)/(4*E*G)
        rs=[b[:,ii] for b in rel.radial(j,y)]
        for t in np.linspace(0,1,a.times):
            rel.c=np.tensordot(tm.weights(td,t),cs,1)
            _,V,U,B,M,H=np.moveaxis(rel._jets(j,y,ang,0.,None,False),-2,0)
            ez=np.array([0.,0.,1.]);n=-np.cross(V,U);n1=-np.cross(ez,U);n2=-np.cross(V,ez)
            area=np.linalg.norm(n,axis=-1);e=dd(V,V);g=dd(U,U);den=vec(e,np.sqrt(e*g),g)*area[...,None]
            record.append(dict(chart=j,v=v,t=float(t),kg=kg,rs=rs,base=(V,U,B,M,H),area=area,e=e,g=g,
                               target=(E[:,None],G[:,None],markprime(j,v)[:,None]),eligible=np.broadcast_to(((kg>a.target_floor)|((v>=.01475)&(v<=.816) if not flatj else ((v>=.469)&(v<=.475))))[:,None],e.shape),sign=1 if flatj else -1))
    def changed(r,cc):
        R=r['rs'];Ac=angular
        return [old+np.einsum('rm,umd->rud',R[rr]@cc,Ac[aa],optimize=True) for old,(rr,aa) in zip(r['base'],[(1,0),(0,1),(2,0),(1,1),(0,2)],strict=True)]
    def tables(r,jet):
        V,U,B,M,H=jet
        nn=-np.cross(V,U);ln=np.linalg.norm(nn,axis=-1);old=r['area'];e=r['e'];g=r['g'];sg=np.sqrt(e*g)
        h=vec(dd(nn,B)/e,dd(nn,M)/sg,dd(nn,H)/g)/old[...,None]
        I=vec(dd(V,V)/e,dd(V,U)/sg,dd(U,U)/g)
        upper=a.curvature_cap*(ln/old)[...,None]*I+h
        lower=a.curvature_cap*(ln/old)[...,None]*I-h
        branch=r['sign']*h
        margin=np.maximum(np.where(((r['v']>.0145)&(r['v']<.04)|(r['v']>.798)&(r['v']<.817)) if r['chart'] in (5,0) else (r['v']>.46)&(r['v']<.476),.00032,0),np.minimum(.0005,a.guard_weight*np.sqrt(np.maximum(0,r['kg']))))[:,None]
        branch[...,0]-=margin;branch[...,2]-=margin
        E,G,dphi=r['target']
        defect=vec(dd(V,V)*dphi**2/E-1,dd(V,U)*dphi/np.sqrt(E*G),dd(U,U)/G-1)
        gu=a.gram_weight*defect;gl=-gu.copy()
        for z in (gu,gl):
            z[...,0]+=a.gram_weight*a.gram_cap;z[...,2]+=a.gram_weight*a.gram_cap
        return (branch,upper,lower,gu,gl)
    def stages(ddc,with_cuts=True):
        cc=ddc.reshape(nb,nm)*unit;worst=1e20;curve=1e20;loc=[];bad=0
        for ix,r in enumerate(record):
            jet=changed(r,cc);vals=tables(r,jet)
            for typ,z in enumerate(vals):
                use=r['eligible'] if typ==0 else np.ones(z.shape[:2],dtype=bool)
                lam=(z[...,0]+z[...,2])/2-np.hypot((z[...,0]-z[...,2])/2,z[...,1])
                if not np.any(use):continue
                val=float(lam[use].min())
                if typ==0:worst=min(worst,val);bad+=int(np.count_nonzero(use&(lam<0)))
                else:curve=min(curve,val)
                if not with_cuts:continue
                for ir,iu in np.argwhere(use&(lam<-1e-6)):
                    ang0=.5*np.arctan2(2*z[ir,iu,1],z[ir,iu,0]-z[ir,iu,2])+np.pi/2
                    loc.append((float(lam[ir,iu]),ix,int(ir),int(iu),typ,float(ang0)))
        return worst,curve,bad,loc
    def cut(ix,ir,iu,typ,t,ddc):
        r=record[ix];p,q=np.cos(t),np.sin(t)
        cc=ddc.reshape(nb,nm)*unit
        arr=[(rr,aa) for rr,aa in [(1,0),(0,1),(2,0),(1,1),(0,2)]]
        radial=[v[ir] for v in r['rs']];harm=[v[iu] for v in angular]
        V,U,B,M,H=[old[ir,iu]+(radial[rr]@cc)@harm[aa] for old,(rr,aa) in zip(r['base'],arr,strict=True)]
        nn=-np.cross(V,U);ln=np.linalg.norm(nn);old=r['area'][ir,iu]
        px=p/np.sqrt(r['e'][ir,iu]);qx=q/np.sqrt(r['g'][ir,iu])
        grad=[np.zeros(3) for _ in range(5)]
        if typ<3:
            sg=r['sign'] if typ==0 else (1 if typ==1 else -1)
            W=px*px*B+2*px*qx*M+qx*qx*H;Y=px*V+qx*U
            f=sg*np.dot(nn,W)/old
            nder=sg*W/old
            if typ==0:
                v=r['v'][ir];buffer=(.0145<v<.04 or .798<v<.817) if r['chart'] in (5,0) else .46<v<.476
                f-=max(.00032 if buffer else 0.,min(.0005,a.guard_weight*np.sqrt(max(0,r['kg'][ir]))))
            else:
                f+=a.curvature_cap*ln/old*np.dot(Y,Y)
                nder+=a.curvature_cap*np.dot(Y,Y)*nn/(old*ln)
                grad[0]=2*a.curvature_cap*ln/old*px*Y;grad[1]=2*a.curvature_cap*ln/old*qx*Y
            grad[0]-=np.cross(U,nder);grad[1]-=np.cross(nder,V)
            grad[2],grad[3],grad[4]=[sg*w*nn/old for w in (px**2,2*px*qx,qx**2)]
        else:
            E,G,dphi=r['target'];px=p*dphi[ir,0]/np.sqrt(E[ir,0]);qx=q/np.sqrt(G[ir,0])
            Y=px*V+qx*U;sg=1 if typ==3 else -1
            f=a.gram_weight*(a.gram_cap+sg*(np.dot(Y,Y)-1))
            grad[0]=2*a.gram_weight*sg*px*Y;grad[1]=2*a.gram_weight*sg*qx*Y
        J=sum(np.outer(radial[rr],harm[aa]@vv) for (rr,aa),vv in zip(arr,grad,strict=True)).ravel()*unit
        return csr_matrix(-J.reshape(1,-1)),f-np.dot(J,ddc)
    a.out.mkdir(parents=True,exist_ok=True);ddc=np.zeros(size);traces=[];constraints=[];rhs=[];keys=set()
    eyez=eye(size,format='csr')
    # Exact B-spline derivative control maps in true meridian arclength. Their
    # coefficient hulls bound all interpolated derivatives, not only grid nodes.
    nr=rel.s.nr;kn=rel.s.bs.t;P=np.zeros((nr+6,nb));P[ii+3,np.arange(nb)]=1.
    count=len(P)-1;D1=5*np.diff(P,axis=0)/(kn[6:6+count]-kn[1:1+count])[:,None]/rel.s.L
    count=len(D1)-1;D2=4*np.diff(D1,axis=0)/(kn[6:6+count]-kn[2:2+count])[:,None]/rel.s.L
    walls=[];wallrhs=[]
    for der,lim in [(D1,.055),(D2,a.second_trust)]:
        der=der[np.any(der!=0,axis=1)];mat=kron(csr_matrix(der*unit),eye(nm,format='csr'),format='csr')
        cap=np.tile([lim]+[lim*.24]*(nm-1),len(der))
        walls.extend([mat,-mat]);wallrhs.extend([cap,cap])
    mat2=walls[-2]
    Tmat=vstack(walls,format='csr');Trhs=np.concatenate(wallrhs)
    boxes=[(-a.coefficient_cap/unit,a.coefficient_cap/unit)]*size
    # All former-shoulder k=3 cosine control signs stay nonnegative. Do not pin
    # the phase or k=6 amplitude at the test latitude. The separate interval
    # verifier recomputes both with the actual output.
    if 5 in ups:
        i3=int(np.where(ups==5)[0][0])
        for k,rad in enumerate(ii):
            left,right=kn[rad+3],kn[rad+9]
            if left<=rel.capq+2/rel.s.spans or right>=1-rel.capq-2/rel.s.spans:
                lb=-max(0.,.88*float(cs[:,rad,5].min()))/unit
                boxes[k*nm+i3]=(max(-a.coefficient_cap/unit,lb),a.coefficient_cap/unit)
    # Finite-difference the actual normalized raw II, cap and fixed-metric
    # functionals independently at a nonzero physical iterate and ray.
    rng=np.random.default_rng(1235);probe=rng.normal(size=size)*.018;step=rng.normal(size=size)
    ix=0;ir=len(record[ix]['v'])//2;iu=len(ang)//3;t=.629
    err=[]
    for typ in range(5):
        J,_=cut(ix,ir,iu,typ,t,probe);p0,q0=np.cos(t),np.sin(t);eps=1e-4
        fi=lambda d:ray(tables(record[ix],changed(record[ix],d.reshape(nb,nm)*unit))[typ][ir,iu],p0,q0)
        fd=(fi(probe+eps*step)-fi(probe-eps*step))/(2*eps)
        analytic=-float((J@step)[0]);err.append(abs(fd-analytic)/(1+abs(analytic)))
    if max(err)>1e-6:raise ValueError(('physical directional derivative mismatch',err))
    print(json.dumps(dict(stage='physical-verify',normalized_disagreements=err)),flush=True)
    bestdd=np.zeros(size);bestweak,bestcap,_,_=stages(bestdd,False)
    bestscore=min(bestweak,bestcap);init_score=bestscore;info=None
    for iteration in range(a.rounds+1):
        weak,capgap,bad,loc=stages(ddc);info=dict(round=iteration,weakest=weak,joint_curvature_and_gram_margin=capgap,negative_samples=bad,cuts=len(constraints),
                                                 accepted_floor=bestscore,accepted_branch=bestweak,accepted_curvature=bestcap)
        print(json.dumps(info),flush=True);traces.append(info)
        if iteration and bestscore>=-1.1e-6:break
        if iteration==a.rounds:break
        used=set();add=0
        for val,idx,ir,iu,typ,t in sorted(loc):
            r=record[idx];cell=(r['chart'],ir,iu,typ)
            if cell in used:continue
            used.add(cell);key=(idx,ir,iu,typ,round(t,7),iteration//4)
            if key in keys:continue
            keys.add(key);row,bb=cut(idx,ir,iu,typ,t,ddc);constraints.append(row);rhs.append(bb);add+=1
            if add>=a.cuts:break
        if not add:break
        J=vstack(constraints,format='csr');b=np.array(rhs)
        mat=hstack([J,-np.ones((len(rhs),1))],format='csr')
        trust=hstack([Tmat,csr_matrix((Tmat.shape[0],1))],format='csr')
        lp=linprog(np.r_[np.zeros(size),1.],A_ub=vstack([mat,trust],format='csr'),b_ub=np.r_[b,Trhs],
                   bounds=boxes+[(0,None)],method='highs-ds',options={'threads':1})
        if not lp.success:raise ArithmeticError(lp.message)
        smax=max(lp.x[-1],0.)+.17*max(0.,-bestscore-max(lp.x[-1],0.))
        # Of the directions attaining at least the retained linear improvement,
        # select the least total native coefficient amplitude.
        # Regularize the actual quintic second-derivative polygon as well
        # as native amplitudes. Small high-frequency controls may have
        # large physical curvature between collocation rows.
        DD=mat2;nd=DD.shape[0];ez=eye(nd,format='csr')
        ma=hstack([J,csr_matrix(J.shape),csr_matrix((J.shape[0],nd))],format='csr')
        ta=hstack([Tmat,csr_matrix(Tmat.shape),csr_matrix((Tmat.shape[0],nd))],format='csr')
        zm=csr_matrix((size,nd));zn=csr_matrix((nd,size))
        objrows=[hstack([eyez,-eyez,zm]),hstack([-eyez,-eyez,zm]),hstack([DD,zn,-ez]),hstack([-DD,zn,-ez])]
        l1=linprog(np.r_[np.zeros(size),np.ones(size),a.bend_price*np.ones(nd)],A_ub=vstack([ma,ta,*objrows],format='csr'),
                   b_ub=np.r_[b+smax+3e-10,Trhs,np.zeros(2*size+2*nd)],bounds=boxes+[(0,None)]*(size+nd),
                   method='highs-ds',options={'threads':1})
        prop=l1.x[:size] if l1.success else lp.x[:size]
        origin=bestdd
        for g in (1.,.5,.25,.125,.0625,.03125,.015625):
            y=origin+g*(prop-origin);wk,cv,_,_=stages(y,False)
            score=min(wk,cv)
            if score>bestscore and cv>=min(bestcap-5e-7,-.0015) and wk>=min(traces[0]['weakest']-.00015,-.0025):
                bestdd=y;bestscore=score;bestweak=wk;bestcap=cv
        # Price the full proposed position as well: its newly violated
        # eigenvectors are the cuts required to remove unobserved oscillations.
        ddc=prop
    ddc=bestdd
    final,capgap,bad,_=stages(ddc,False)
    if min(final,capgap)<=init_score+1e-6 or final<min(traces[0]['weakest']-.00016,-.00251):
        print(json.dumps(dict(stage='no-restoration',final=final,cap=capgap)),flush=True);return
    out=cs.copy()
    for k in range(len(cs)):out[k][np.ix_(ii,ups)]+=ddc.reshape(nb,nm)*unit
    packed=np.stack([rel.phy.pack(c) for c in out]);pack['temporal']=packed;dest=a.out/'restored.npz';tmp=dest.with_suffix('.tmp.npz')
    np.savez(tmp,**pack);os.replace(tmp,dest)
    result=dict(stage='physical-restoration',parent=a.allow_warm,coefficient=hashlib.sha256(packed.tobytes()).hexdigest(),
                archive=hashlib.sha256(dest.read_bytes()).hexdigest(),derivative_checks=err,actual_max_control=float(abs(ddc).max()*unit),
                angular_modes=[0]+a.extra_modes,active_radial=ii.tolist(),before=traces[0],after=dict(weakest=final,joint_curvature_and_gram_margin=capgap,negative_samples=bad),
                fixed_k3_k6=not np.any(out[:,:,[5,6,11,12]]!=cs[:,:,[5,6,11,12]]),
                temporal_polarization_spread=float(np.max(np.ptp(out,axis=0))),settings=vars(a))
    (a.out/'receipt.json').write_text(json.dumps(result,default=str));print(json.dumps(result,default=str),flush=True)


if __name__=='__main__':main()
