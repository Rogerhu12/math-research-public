"""Whole material L2-to-L2 momentum-to-height propagation through both critical collars."""
import argparse,json,hashlib
from decimal import Decimal,localcontext
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from r508_material_taylor import Taylor,poly
from r508_material_field import centered,radial_fields,scalar_fields
from whole_material_wronskian import germ_values
from material_positive_poisson import FullAngular,hi,lo,exp,intersect

def mag(v):return Ball(hi(Ball(v.mag())))
def upp(x):return Ball(hi(x))
def maxb(*vals):return Ball(max(hi(v) for v in vals))
def pos(v):return Ball(max(0.,hi(v)))
def sym(b):return Ball(0.,hi(b))
def sqrt(v):return v.sqrt()
def positive_ratio(a,b):
    al,ah=a.hull();bl,bh=b.hull()
    al=np.nextafter(al,-np.inf);ah=np.nextafter(ah,np.inf)
    bl=np.nextafter(bl,-np.inf);bh=np.nextafter(bh,np.inf)
    if np.min(al)<=0 or np.min(bl)<=0:raise ValueError('bad signs in positive quotient')
    return Ball.endpoints(np.nextafter(al/bh,-np.inf),np.nextafter(ah/bl,np.inf))
def positive_product(a,b):
    al,ah=a.hull();bl,bh=b.hull()
    al=np.nextafter(al,-np.inf);ah=np.nextafter(ah,np.inf)
    bl=np.nextafter(bl,-np.inf);bh=np.nextafter(bh,np.inf)
    if np.min(al)<=0 or np.min(bl)<=0:raise ValueError('bad signs in positive product')
    return Ball.endpoints(np.nextafter(al*bl,-np.inf),np.nextafter(ah*bh,np.inf))
def urt(a):return upp(a).sqrt()
def row(s):return Ball.endpoints(s[0],s[1])
def q_at(AF,i,l,r,reg):
    x=centered(l,r,Ball(AF.Z.times[i]))/(Ball(AF.Z.times[i+1])-Ball(AF.Z.times[i]))
    q=[poly([mat.at(j+2) for j in range(6)],x) for mat in AF.base(i)[:2]]
    if reg=='inside':
        z=centered(l,r,Ball(5.05))/(Ball(6.)-Ball(5.05));b=z*z*z*(1-z)*(1-z)*(1-z)
        for k in range(2):q[k]=q[k]+b*((2*z-1)*AF.bubbles[k].at(1)+AF.bubbles[k].at(0))
    return q
def coef(AF,i,m,rowroot,l,r,root,side,isgerm,pulse,local_width=.05):
    eps=1-2*side;u,k,kp,w=m;J=w*w
    reg='before' if r<=5.05 else 'after' if l>=6. else 'inside'
    (v,a,aa,aaa),(p,pa,paa,_)=scalar_fields(AF,i,l,r,reg)
    q,qa=q_at(AF,i,l,r,reg)
    C=(aa+u*p)/J-1;S=(q-u*p)/J-1;M=(pa-u*a)/J
    W=2*v-(p*p+a*a)/J
    delta=(1.121e-7,.000019363,3.813e-8,1.990e-7,.00020518) if pulse else (1.007e-9,1.007e-9,1.007e-9,7.203e-11,2.08e-8)
    C=intersect(C.rng()+Ball(0.,delta[0]),-7.54,-.387)
    S=intersect(S.rng()+Ball(0.,delta[1]),-8.153,8.153)
    M=intersect(M.rng()+Ball(0.,delta[2]),-1.143,1.143)
    W=intersect(W.rng()+Ball(0.,delta[3]),.63,7.01)
    P=p.rng()+Ball(0.,4e-7 if pulse else 4e-11);A=a.rng()+Ball(0.,4e-8 if pulse else 7e-12)
    F=Ball(0.,delta[4]);Deltak=8.216e-6 if pulse else 0.
    kap=(-k).rng()
    if not isgerm:
        if lo((Ball.endpoints(l,r)-root)*eps)<=.000001:raise ValueError('uncovered trimmed root')
        kap=intersect(kap,.0021 if pulse else .00000227345,.03 if pulse else .9124725)
    kn=kap+Ball(0.,Deltak);us=u.rng()+Ball(0.,3e-8 if pulse else 0.)
    jt=J.rng()*(1+Ball(0.,2.1e-10 if pulse else 0.));wt=w.rng()*(1+Ball(0.,1.1e-10 if pulse else 0.))
    h=eps*(us*S/C+P*F/(C*W))
    dw=-2*eps*P*(-kn/jt+F/W)/C
    ga=h-eps*us-dw;gd=-h-eps*us-dw
    if isgerm:logloss=Ball(0.);slope=None
    else:
        if lo(kap)<=0 or lo(kn)<=0:raise ValueError('nonpositive interior curvature')
        slope=eps*kp.rng();logloss=pos(slope)/Ball(lo(kap))
    ws=W.sqrt()
    a0=positive_ratio(positive_product(W,ws),-C)
    d0=positive_ratio(Ball(1.),positive_product(positive_product(jt,-C),ws))
    Q=positive_ratio(positive_product(wt,-C),ws)
    t=(Ball.endpoints(l,r)-root)*eps;tlim=hi(t)
    if isgerm:
        mu=row(rowroot['kap'][0]);invint=None
        kaMax=Ball(max(0.,hi(mu*t))+1e-13)
    else:kaMax=upp(kn);mu=kn/Ball(max(tlim,1e-25));invint=None
    local={}
    if lo(t)<local_width:
        # Actual normalized third angular jets on the pulse change by less than .002.
        # Indeed all added trigonometric terms have degree <=21 and the pure
        # radial scaling contributes <2.1e-10 of the base angle derivative.
        ce=.002 if pulse else 5e-8
        Ca=((aaa+u*pa)/J).rng()+Ball(0.,ce)
        Sa=((qa-u*pa)/J).rng()+Ball(0.,ce)
        Ma=((paa-u*aa)/J).rng()+Ball(0.,ce)
        Wa=-2*(P*M+A*C)
        Fa=Sa*C+S*Ca-2*M*Ma+kn*Wa/jt
        Pa=pa.rng()+Ball(0.,1e-6 if pulse else 2e-9)
        Ha=eps*(us*(Sa/C-S*Ca/(C*C))+(Pa*F+P*Fa)/(C*W)
                -P*F*(Ca/C+Wa/W)/(C*W))
        if tlim<.000099 and not pulse:mu=Ball(max(lo(mu),[18.,1.8][side]))
        local=dict(lwa=mag(Wa/W),ha=mag(Ha),mu=Ball(lo(mu)))
    return dict(H=h,ga=ga,gd=gd,lk=logloss,a=a0,d=d0,q=Q,w=wt,j=jt,W=W,F=F,k=kaMax,
                kbase=kap,t=t,dt=Ball(r)-Ball(l),mu=mu,local=local,isgerm=isgerm,slope=slope,c=mag(M/C),
                km=Ball(lo(kn)) if not isgerm else None)

def half(data,side,nt=512,physical=False,collect=False):
    Z=Scalar(data/'meta.json',data/'jets.bin');AF=FullAngular(Z,nt)
    rows=[json.loads(v) for v in (data/'metric.ndjson').read_text().splitlines()]
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    rl=np.array([v['l'] for v in rows]);rr=np.array([v['r'] for v in rows]);gr=json.loads((data/'roots.json').read_text())
    rt=[row(gr[j]['root']) for j in range(2)];root=rt[side];eps=1-2*side
    start=lo(root) if not side else hi(root);mid=5.45176731631273
    # This one dyadic time is deliberately common to both inward estimates.
    l0,l1=sorted((start,mid));lv=[.001,.003,.006,.010,.015,.025,.04]
    cuts=[l0,l1,5.05,6.,rl[0],rr[-1]]
    for d in lv+[.000018,.00005,.00009,.00012,.00024,.00048,.00096,.00192,.00384,.00768,.01536,.03072]:cuts.extend([(root+eps*d).hull()[0],(root+eps*d).hull()[1]])
    nlo=lo(rt[1]-Ball(.0183));nhi=hi(rt[1]-Ball(.00097))
    cuts.extend([nlo,nhi])
    if side:cuts.extend([hi(rt[1]-Ball(.0183)),lo(rt[1]-Ball(.00097))])
    xs=np.unique(np.r_[cuts,rl,Z.times]);xs=xs[(xs>=l0)&(xs<=l1)]
    cells=[];qstart=None;rootmin=1e8;rootmax=0.
    for ii in (range(len(xs)-1) if not side else range(len(xs)-2,-1,-1)):
        l,r=xs[ii:ii+2];i=Z.times.searchsorted(l,'right')-1
        if i<0 or r>Z.times[i+1]:raise ValueError('scalar splitting')
        kg=(r<=rl[0] if not side else l>=rr[-1])
        if kg:m=germ_values(gr[side],side,l,r)
        else:
            j=rl.searchsorted(l,'right')-1
            if j<0 or r>rows[j]['r']:raise ValueError('metric splitting')
            if hi((Ball.endpoints(l,r)-root)*eps)<=.000019:
                kg=True;m=germ_values(gr[side],side,l,r)
            else:m=radial_fields(rows[j],l,r)
        z=coef(AF,i,m,gr[side],l,r,root,side,kg,l<nhi and r>nlo,.26 if collect else .05)
        z['logInt']=z['dt']*z['lk']
        if physical and not kg and lo(z['slope'])>=0:
            # Integrate -(log kappa)' exactly on a sign-definite cell in inward time.
            first,last=(l,r) if not side else (r,l)
            kh=hi((-radial_fields(rows[j],first,first)[1]).rng())
            kl=max(.00000227345,lo((-radial_fields(rows[j],last,last)[1]).rng()))
            with localcontext() as ctx:
                ctx.prec=50
                lg=(Decimal.from_float(kh)/Decimal.from_float(kl)).ln().next_plus()
                z['logInt']=Ball(max(0.,np.nextafter(float(lg)+1e-13,np.inf)))
        if l<=hi(root) and r>=lo(root):
            rootmin=min(rootmin,lo(z['q']));rootmax=max(rootmax,hi(z['q']))
        cells.append(z)
    if xs[0]>lo(root) or xs[-1]<hi(root) or not (0<rootmin<=rootmax<1e8):
        raise ValueError('initial density misses the exact root')
    qstart=Ball.endpoints(rootmin,rootmax)
    if collect:return cells,qstart,mid
    htop=Ball(0.);hlow=Ball(0.);ex1=Ball(0.);ex0=Ball(0.);haInt=Ball(0.)
    local=[dict(dhi=0.,dlo=1e20,ahi=0.,ax=0.,mu=1e20,drift=0.,physdl=1e20) for _ in lv]
    omega=Ball(1.);mean=Ball(1.)
    lc=Ball(0.);diag1=Ball(0.);diag0=Ball(0.);cross1=Ball(0.);cross0=Ball(0.)
    for z in cells:
        width=z['dt'];htop+=width*pos(z['H']);hlow-=width*pos(-z['H'])
        jac=Ball.endpoints(lo(qstart)*lo(exp(hlow))/hi(z['q'])*(1-1e-14),
                           hi(qstart)*hi(exp(htop))/lo(z['q'])*(1+1e-14))
        aa=positive_ratio(z['a'],jac);dd=positive_ratio(z['d'],jac)
        # Rates without either singular square root; singular defect is integrated separately.
        k=z['k'];sk=k.sqrt();ivW=(z['W']*z['W'].sqrt()).recip()
        V0=2*ivW;Vf=3*z['j']*mag(z['F'])*ivW/z['W']
        if z['isgerm']:
            # Integral across a subinterval of t^-1/2 is at most 2 sqrt(width).
            invwidth=2*(width/Ball(lo(z['mu']))).sqrt()
        else:invwidth=width/z['km'].sqrt()
        # Coercive energy at order +1 on (y,p).
        e1diag=maxb(z['gd'],-z['ga']+z['lk'],z['ga'],Ball(0.))
        e1couple=sk*(omega+z['a']*V0)/omega.sqrt()
        e1sing=z['a']*Vf/omega.sqrt()
        # Conjugate energy on (y, I(p-pmean),pmean) at order zero.
        e0diag=maxb(z['ga'],-z['gd']+z['lk'],z['lk'],Ball(0.))
        e0mean=urt(upp(aa)/mean)
        # The inverse derivative is nonlocal; separate its two multiplication norms.
        invd=(Ball(lo(dd)).sqrt()*3).recip()
        e0c=sk*(upp(e0mean*(1+V0*jac*mean))+upp(V0*jac*urt(aa))*invd)
        e0s=upp(Vf*jac*mean*e0mean)+upp(Vf*jac*urt(aa))*invd
        if physical:
            # Material primitive v_theta = p-mean p. Its transport equation
            # includes -c*mean(p), and uses I(Vy) with unweighted spatial mean.
            # All transmission estimates here are in physical material angle.
            ed1=maxb(z['gd'],mag(z['ga']),Ball(0.))
            ed0=maxb(z['ga'],-z['gd'],Ball(0.))
            zz=urt(z['a']);invds=(Ball(lo(z['d'])).sqrt()*3).recip()
            hz=sk*zz*(1+V0*mean)/mean.sqrt()
            hv=sk*invds*upp(V0*zz)
            vz=z['c']/(Ball(lo(z['d']))*mean).sqrt()
            e0couple=maxb(hz+hv,hv+vz,hz+vz)
            e0sing=upp(Vf*zz)*(mean.sqrt()+invds)
            diag1+=width*ed1;diag0+=width*ed0
            cross1+=width*upp(e1couple)+invwidth*upp(e1sing)
            cross0+=width*e0couple+invwidth*e0sing
            lc+=z['logInt']
            ex1=(diag1+cross1+lc)/2;ex0=(diag0+cross0+lc)/2
        else:
            ex1+=(width*(e1diag+upp(e1couple))+invwidth*upp(e1sing))/2
            ex0+=(width*(e0diag+upp(e0c))+invwidth*upp(e0s))/2
        if z['local']:
            haInt+=width*z['local']['ha']*jac
            logax=z['local']['lwa']*jac+Ball([3.66,.673][side])+haInt
            for d,a in zip(lv,local):
                if lo(z['t'])<=d:
                    a['ahi']=max(a['ahi'],hi(aa));a['dhi']=max(a['dhi'],hi(dd))
                    a['dlo']=min(a['dlo'],lo(dd));a['ax']=max(a['ax'],hi(aa*logax))
                    a['mu']=min(a['mu'],lo(z['local']['mu']))
                    a['drift']=max(a['drift'],hi(z['c']));a['physdl']=min(a['physdl'],lo(z['d']))
    # Perturbed curvature's signed log variation, charged only on the northern pulse.
    extra=Ball(.035347 if side else 0.)/2
    G1=exp(ex1+extra);G0=exp(ex0+extra)
    strong=maxb(z['a']/omega,positive_ratio(Ball(1.),z['d']),z['k']/Ball(lo(z['a']))).sqrt()
    weak=maxb(z['a'],z['k']*z['d'],z['k']/(mean*Ball(lo(jac)))).sqrt()
    if physical:weak=maxb(z['a'],z['k']*z['d'],z['k']/mean).sqrt()
    costs=[]
    for t0,la in zip(lv,local):
        A,D,Dlo,Ax,m=[Ball(la[name]) for name in ('ahi','dhi','dlo','ax','mu')]
        if lo(m)<=0:continue
        # The dyadic band [n,2n) begins at physical n=3; ell=t0*(3/n)^(2/3).
        ell=Ball(t0);shape=Ball(1.172);n=Ball(3.)
        h1=ell*(D.sqrt()*(Ax+2*n*A)+(omega*A).sqrt())+shape*(A/(m*ell)).sqrt()
        h0=ell*A.sqrt()+shape/(n*(Dlo*m*ell).sqrt())
        c1=h1*G1*strong;c0=h0*G0*weak
        hmean=ell*(D.sqrt()*Ax+(omega*A).sqrt())+shape*(A/(m*ell)).sqrt()
        lmean=ell*A.sqrt()+shape*(mean/(m*ell)).sqrt()
        if physical:lmean+=shape*Ball(la['drift'])*(ell/(m*Ball(la['physdl']))).sqrt()
        # The interpolation costs are for band [3*2^j, 6*2^j) and include 2^(-j/6).
        band=(c0*c1).sqrt();dc=(hmean*lmean*G0*G1*weak*strong).sqrt()
        total=(dc*dc+band*band*Ball(4.848)).sqrt() # 1/(1-2^(-1/3))<4.848
        costs.append(dict(layer=t0,band=hi(band),mean=hi(dc),total=hi(total)))
    return dict(side=side,cells=len(cells),mid=mid,logE1=hi(ex1+extra),logE0=hi(ex0+extra),
                physicalPrimitive=physical,logAdverse=hi(lc),diagonal=[hi(diag1),hi(diag0)],cross=[hi(cross1),hi(cross0)],gain1=hi(G1),gain0=hi(G0),rootJMid=[lo(jac),hi(jac)],local=local,fees=costs)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int,required=True);p.add_argument('--nodes',type=int,default=512)
    p.add_argument('--physical',action='store_true')
    a=p.parse_args();v=half(a.data,a.side,a.nodes,a.physical);a.out.write_text(json.dumps(v,indent=2)+'\n');print(json.dumps(v),flush=True)
