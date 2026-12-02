"""Axial Bernstein-time repair with full physical shape-operator pricing and complete low harmonics."""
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
    ap.add_argument('--target-floor',type=float,default=1e-5)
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
    ups=np.array([0]+[c for k in a.extra_modes for c in (2*k-1,2*k)])
    if any(k<=0 or k%3 or k>len(rel.s.ks) for k in a.extra_modes) or len(set(ups))!=len(ups):raise ValueError('angular list must contain distinct positive cyclic harmonics')
    angular=[rel.phy.angular(ang,k)[:,ups,2] for k in range(3)]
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
    # The controls include the complete dyadic support footprint of the six
    # independent curvature witnesses, with collars on both sides.
    rr=np.arange(rel.s.nr);center=np.array([np.mean(rel.s.bs.t[i+4:i+9]) for i in rr]);active=np.zeros_like(rr,dtype=bool)
    for j in chs:
        edges=(.22,.83) if j in (4,1) else (0.,.16)
        q=A.qpos(rel.s,j,coord(j,mark(j,np.array(edges))))
        active|=(center>=min(q)-.004)&(center<=max(q)+.004)
    active&=~rel.eq;ii=np.flatnonzero(active);nb=len(ii);nm=len(ups);size=nb*nm;unit=1.e-4
    if not nb or not nm:raise ValueError('empty controls')
    record=[]
    def vec(x,y,z):return np.stack((x,y,z),axis=-1)
    def ray(B,p,q):return B[...,0]*p*p+2*B[...,1]*p*q+B[...,2]*q*q
    for j in chs:
        flatj=j in (4,1)
        v=np.unique(np.r_[np.r_[np.linspace(0,1,35),np.linspace(.40,.51,a.flat_lines)] if flatj else np.r_[np.linspace(0,1,51),np.linspace(.009,.044,a.curved_lines)],
                          [.3,.46,.47,.472,.474,.475,.49] if flatj else [.003,.0147,.015,.017,.023,.024,.025,.026,.027,.03125,.032,.034,.042,.062,.10]])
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
            b0=vec(dd(n,B),dd(n,M),dd(n,H))/den
            bv=vec(dd(n1,B),dd(n1,M),dd(n1,H))/den;bu=vec(dd(n2,B),dd(n2,M),dd(n2,H))/den
            b2=n[...,2,None]/den
            proj=vec(dd(V[...,:2],V[...,:2]),dd(V[...,:2],U[...,:2]),dd(U[...,:2],U[...,:2]))
            cap=a.curvature_cap*abs(n[...,2,None])*proj/den
            record.append(dict(chart=j,v=v,t=float(t),kg=kg,rs=rs,B=b0,bv=bv,bu=bu,b2=b2,cap=cap,
                               eligible=np.broadcast_to((kg>a.target_floor)[:,None],b0.shape[:2]),sign=1 if flatj else -1,
                               n=n,n1=n1,n2=n2,area=area,V=V,U=U,e=e,g=g,sg=np.sqrt(e*g)))
    def physical_cap(r,dv,du):
        nn=r['n']+dv[...,None]*r['n1']+du[...,None]*r['n2']
        ratio=np.linalg.norm(nn,axis=-1)/r['area']
        ez=r['V'][...,2];uz=r['U'][...,2]
        ff=dd(r['V'],r['U']);e=r['e'];g=r['g']
        forms=vec(1+(2*ez*dv+dv**2)/e,
                  (ff+ez*du+uz*dv+dv*du)/r['sg'],1+(2*uz*du+du**2)/g)
        return a.curvature_cap*ratio[...,None]*forms
    def stages(ddc,with_cuts=True):
        cc=ddc.reshape(nb,nm)*unit;worst=1e20;curve=1e20;loc=[];bad=0
        for ix,r in enumerate(record):
            rr=r['rs']
            z0=rr[0]@cc;z1=rr[1]@cc;z2=rr[2]@cc
            v1=z1@angular[0].T;u1=z0@angular[1].T
            second=np.stack((z2@angular[0].T,z1@angular[1].T,z0@angular[2].T),axis=-1)
            xx=r['B']+r['bv']*v1[...,None]+r['bu']*u1[...,None]+r['b2']*second
            margin=np.minimum(.0005,a.guard_weight*np.sqrt(np.maximum(0,r['kg'])))
            newcap=physical_cap(r,v1,u1)
            for typ,sig,base in [('branch',r['sign'],np.zeros_like(xx)),('upper',1,newcap),('lower',-1,newcap)]:
                z=base+sig*xx
                if typ=='branch':
                    z=z.copy();z[...,0]-=margin[:,None];z[...,2]-=margin[:,None];use=r['eligible']
                else:use=np.ones(xx.shape[:2],dtype=bool)
                lam=(z[...,0]+z[...,2])/2-np.hypot((z[...,0]-z[...,2])/2,z[...,1])
                if not np.any(use):continue
                smallest=float(np.min(lam[use]))
                if typ=='branch':worst=min(worst,smallest);bad+=int(np.count_nonzero(use&(lam<0)))
                else:curve=min(curve,smallest)
                if not with_cuts:continue
                for ir,iu in np.argwhere(use&(lam<-.000001)):
                    ang0=.5*np.arctan2(2*z[ir,iu,1],z[ir,iu,0]-z[ir,iu,2])+np.pi/2
                    loc.append((float(lam[ir,iu]),ix,int(ir),int(iu),typ,sig,float(ang0),float(v1[ir,iu]),float(u1[ir,iu])))
        return worst,curve,bad,loc
    def cut(ix,ir,iu,typ,sg,t,dv,du):
        r=record[ix];p,q=np.cos(t),np.sin(t)
        w1=ray(r['bv'][ir,iu],p,q);w2=ray(r['bu'][ir,iu],p,q);nv=r['b2'][ir,iu];rr=[v[ir] for v in r['rs']];aa=[v[iu] for v in angular]
        J=(np.outer(rr[1],aa[0])*w1+np.outer(rr[0],aa[1])*w2+nv[0]*p*p*np.outer(rr[2],aa[0])+
             2*nv[1]*p*q*np.outer(rr[1],aa[1])+nv[2]*q*q*np.outer(rr[0],aa[2]))*sg*unit
        base=sg*ray(r['B'][ir,iu],p,q)
        if typ!='branch':
            # Exact Newton row of curvature_cap*|N_graph|/|N_parent|*I_graph(ray).
            # The retained inequality is a tangent plane. The actual nonlinear
            # matrix is always re-evaluated on every sample in the line search.
            V,U=r['V'][ir,iu],r['U'][ir,iu]
            nn=r['n'][ir,iu]+dv*r['n1'][ir,iu]+du*r['n2'][ir,iu]
            nq=np.linalg.norm(nn);old=r['area'][ir,iu];ratio=nq/old
            px=p/np.sqrt(r['e'][ir,iu]);qx=q/np.sqrt(r['g'][ir,iu])
            X=px*V+qx*U;X[2]+=px*dv+qx*du;E=np.dot(X,X)
            cv=a.curvature_cap*ratio*E
            gv=a.curvature_cap*(np.dot(nn,r['n1'][ir,iu])*E/(old*nq)+2*ratio*X[2]*px)
            gu=a.curvature_cap*(np.dot(nn,r['n2'][ir,iu])*E/(old*nq)+2*ratio*X[2]*qx)
            J+=unit*(gv*np.outer(rr[1],aa[0])+gu*np.outer(rr[0],aa[1]))
            base+=cv-gv*dv-gu*du
        else:base-=min(.0005,a.guard_weight*np.sqrt(max(0,r['kg'][ir])))
        return csr_matrix(-J.reshape(1,-1)),base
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
    bestdd=np.zeros(size);bestweak,bestcap,_,_=stages(bestdd,False)
    bestscore=min(bestweak,bestcap);init_score=bestscore;info=None
    for iteration in range(a.rounds+1):
        weak,capgap,bad,loc=stages(ddc);info=dict(round=iteration,weakest=weak,curvature_margin=capgap,negative_samples=bad,cuts=len(constraints),
                                                 accepted_floor=bestscore,accepted_branch=bestweak,accepted_curvature=bestcap)
        print(json.dumps(info),flush=True);traces.append(info)
        if iteration and bestscore>=-1.1e-6:break
        if iteration==a.rounds:break
        used=set();add=0
        for val,idx,ir,iu,typ,sg,t,dv,du in sorted(loc):
            r=record[idx];cell=(r['chart'],ir,iu,typ)
            if cell in used:continue
            used.add(cell);key=(idx,ir,iu,typ,round(t,7),round(dv,8) if typ!='branch' else 0,round(du,8) if typ!='branch' else 0)
            if key in keys:continue
            keys.add(key);row,bb=cut(idx,ir,iu,typ,sg,t,dv,du);constraints.append(row);rhs.append(bb);add+=1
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
        ma=hstack([J,csr_matrix(J.shape)],format='csr')
        ta=hstack([Tmat,csr_matrix(Tmat.shape)],format='csr')
        l1a=vstack([hstack([eyez,-eyez]),hstack([-eyez,-eyez])],format='csr')
        l1=linprog(np.r_[np.zeros(size),np.ones(size)],A_ub=vstack([ma,ta,l1a],format='csr'),
                   b_ub=np.r_[b+smax+3e-10,Trhs,np.zeros(2*size)],bounds=boxes+[(0,None)]*size,
                   method='highs-ds',options={'threads':1})
        prop=l1.x[:size] if l1.success else lp.x[:size]
        origin=bestdd
        for g in (1.,.5,.25,.125,.0625,.03125,.015625):
            y=origin+g*(prop-origin);wk,cv,_,_=stages(y,False)
            score=min(wk,cv)
            if cv>=min(bestcap-2e-7,-1e-6) and score>bestscore:
                bestdd=y;bestscore=score;bestweak=wk;bestcap=cv
        # Price the full proposed position as well: its newly violated
        # eigenvectors are the cuts required to remove unobserved oscillations.
        ddc=prop
    ddc=bestdd
    final,capgap,bad,_=stages(ddc,False)
    if final<=traces[0]['weakest']+1e-6 or capgap<min(traces[0]['curvature_margin']-1e-6,-.002):
        print(json.dumps(dict(stage='no-restoration',final=final,cap=capgap)),flush=True);return
    out=cs.copy()
    for k in range(len(cs)):out[k][np.ix_(ii,ups)]+=ddc.reshape(nb,nm)*unit
    packed=np.stack([rel.phy.pack(c) for c in out]);pack['temporal']=packed;dest=a.out/'restored.npz';tmp=dest.with_suffix('.tmp.npz')
    np.savez(tmp,**pack);os.replace(tmp,dest)
    result=dict(stage='physical-restoration',parent=a.allow_warm,coefficient=hashlib.sha256(packed.tobytes()).hexdigest(),
                archive=hashlib.sha256(dest.read_bytes()).hexdigest(),actual_max_control=float(abs(ddc).max()*unit),
                angular_modes=[0]+a.extra_modes,active_radial=ii.tolist(),before=traces[0],after=dict(weakest=final,curvature_margin=capgap,negative_samples=bad),
                fixed_k3_k6=not np.any(out[:,:,[5,6,11,12]]!=cs[:,:,[5,6,11,12]]),
                temporal_polarization_spread=float(np.max(np.ptp(out,axis=0))),settings=vars(a))
    (a.out/'receipt.json').write_text(json.dumps(result,default=str));print(json.dumps(result,default=str),flush=True)


if __name__=='__main__':main()
