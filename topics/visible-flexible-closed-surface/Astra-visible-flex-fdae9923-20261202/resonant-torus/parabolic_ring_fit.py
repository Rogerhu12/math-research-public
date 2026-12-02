"""Physical localized axisymmetric corrections selected at all sign-changing target parallels."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from meridian_piecewise_evaluator import activate
activate()
from released_field_provider import ReleasedField

def dot(a,b):return np.sum(a*b,axis=-1)
def vec(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def states(jets,e,g,uu,t):
    x,v,w,a,b,c=jets
    cr=np.cross(v,w);ar=dot(cr,cr);area=np.sqrt(ar);n=cr/area[:,:,None]
    E,F,G=dot(v,v),dot(v,w),dot(w,w);A,B,C=dot(n,a),dot(n,b),dot(n,c)
    K=(A*C-B*B)/ar;H=(A*G-2*B*F+C*E)/(2*ar)
    root=np.sqrt(np.maximum(0,H*H-K));kp=H+root;kn=H-root
    kappa=np.where(abs(kp)>=abs(kn),kp,kn);kmax=abs(kappa)
    xx=-(B-kappa*F);xy=A-kappa*E;yx=-(C-kappa*G);yy=B-kappa*F
    use=xx*xx+xy*xy>=yx*yx+yy*yy
    ty=np.where(use,xx,yx);tu=np.where(use,xy,yy)
    mag=np.sqrt(np.maximum(1e-30,E*ty*ty+2*F*ty*tu+G*tu*tu))
    ty/=mag;tu/=mag
    P=(v-w*t[:,:,None])/np.sqrt(e)[:,:,None];Q=w/(uu*np.sqrt(g))[:,:,None]
    ee=dot(P,P)-1;ff=dot(P,Q);gg=dot(Q,Q)-1
    norm=abs(ee+gg)/2+np.hypot((ee-gg)/2,ff)
    return (v,w,a,b,c,ar,area,n,A,B,C,K,P,Q,kappa,ty,tu),norm,kmax,np.stack([ee,ff,gg],axis=-1)
def exact_jvp(st,vv,ww,aa,bb,cc,e,g,uu,t):
    v,w,a,b,c,ar,area,n,A,B,C,K,P,Q,kappa,ty,tu=st
    crp=np.cross(vv,w)+np.cross(v,ww)
    dr=dot(crp,n)
    np1=(crp-n*dr[:,:,None])/area[:,:,None]
    Ap=dot(np1,a)+dot(n,aa);Bp=dot(np1,b)+dot(n,bb);Cp=dot(np1,c)+dot(n,cc)
    Kp=(Ap*C+A*Cp-2*B*Bp)/ar-2*K*dr/area
    pp=(vv-ww*t[:,:,None])/np.sqrt(e)[:,:,None];qq=ww/(uu*np.sqrt(g))[:,:,None]
    Ep=2*dot(v,vv);Fp=dot(v,ww)+dot(w,vv);Gp=2*dot(w,ww)
    dk=np.sign(kappa)*(ty*ty*(Ap-kappa*Ep)+2*ty*tu*(Bp-kappa*Fp)+tu*tu*(Cp-kappa*Gp))
    return Kp,np.stack([2*dot(P,pp),dot(P,qq)+dot(pp,Q),2*dot(Q,qq)],axis=-1),dk
def frame(sy,su,component,p,u,m,pol):
    p=p[:,None];f=lambda k:m**k*(np.sin(m*u+k*np.pi/2) if pol else np.cos(m*u+k*np.pi/2))
    f0=f(0);f1=f(1);f2=f(2)
    if component==2:
        return vec(0*p*f0,0*p*f0,p*(f0,f1,f2)[su])
    if su==0:return vec(p*f0,0*p*f0,0*p*f0)
    if su==1:return vec(p*f1,p*f0,0*p*f0)
    return vec(p*(f2-f0),2*p*f1,0*p*f0)
def fit_band(original,reference,base,root,left,right,ns,nu,ny,modes=((0,0),),curvature_cuts=True):
    from reference_audit import radial_metric
    ys=np.unique(np.r_[np.linspace(left,right,ny),(np.arange(30)+.37)/30*(right-left)+left,
                       root+np.array([-1e-6,-1e-8,0.,1e-8,1e-6])])
    ang=2*np.pi*(np.arange(nu)+.387)/(3*nu)
    knots=np.r_[np.repeat(left,6),np.linspace(left,right,ns+1)[1:-1],np.repeat(right,6)]
    spline=BSpline(knots,np.eye(len(knots)-6),5)
    Bs=[spline(ys,nu=i)[:,3:-3] for i in range(3)];nb=Bs[0].shape[1]
    J0=[];eref=[];gref=[];UUs=[];Ts=[];Ks=[]
    for y in np.array_split(ys,max(1,len(ys)//8)):
        _,e,g,uu,t=reference.evaluate(y,ang)
        J0.append(base.jets(y,ang));eref.append(e);gref.append(g);UUs.append(uu);Ts.append(t)
        Ks.append(radial_metric(original.jets(y,reference.u),True)[0][5][:,0])
    jets0=tuple(np.concatenate([v[j] for v in J0]) for j in range(6))
    e,g,uu,t,K0=map(np.concatenate,[eref,gref,UUs,Ts,Ks]);pos=K0>=-1e-7
    hj=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));deltas=[]
    scale=1e-4
    labels=[]
    for m,pol in modes:
        for comp in (0,2):
            labels.append((m,pol,comp))
            for j in range(nb):
                deltas.append([frame(d,h,comp,scale*Bs[d][:,j],ang,m,pol) for d,h in hj])
    nvar=len(deltas);coeff=np.zeros(nvar)
    def evaluate(p):
        vals=[a.copy() for a in jets0]
        for amplitude,dirs in zip(p,deltas):
            if amplitude:
                for j,d in enumerate(dirs):vals[j]+=amplitude*d
        return states(vals,e,g,uu,t)
    # A support boundary can lie in the strict elliptic region, so there too
    # check the entire actual state. Only its local replacement is optimized.
    targetK=.01
    def merit(st,norm,km):
        violation=max(0.,targetK-float(st[11][pos].min()))
        return violation+4*float(norm.max())+2*max(0.,float(km.max())-7.7)
    angles=np.arange(12)*np.pi/12;directions=np.stack([np.cos(angles)**2,2*np.sin(angles)*np.cos(angles),np.sin(angles)**2],axis=1)
    for it in range(12):
        st,norm,km,gram=evaluate(coeff);K=st[11]
        kmin=float(K[pos].min());peak=float(norm.max())
        print('band',root,it,'Kmin',kmin,'Gram',peak,'maxcurv',float(km.max()),flush=True)
        if kmin>=.008 and it>1:break
        dK=[];dG=[];dcurv=[]
        for ds in deltas:
            k,gg,dk=exact_jvp(st,*ds[1:],e,g,uu,t);dK.append(k);dG.append(gg);dcurv.append(dk)
        dK=np.stack(dK,axis=-1);dG=np.stack(dG,axis=-1);dcurv=np.stack(dcurv,axis=-1)
        al=[];bl=[]
        # tangent cuts at physically worst observed directions on each radial row
        for i in range(len(ys)):
            ci=np.argpartition(-km[i],min(7,nu-1))[:8] if curvature_cuts else []
            for u in ci:
                al.append(np.r_[dcurv[i,u],0.,-.2,0.]);bl.append(7.56-km[i,u])
            if pos[i]:
                ids=np.argpartition(K[i],min(7,nu-1))[:8]
                for u in ids:
                    al.append(np.r_[-dK[i,u],0.,-1.,0.]);bl.append(K[i,u]-targetK)
            ids=np.unique(np.r_[np.argpartition(-norm[i],min(5,nu-1))[:6],np.arange(0,nu,max(1,nu//8))])
            for u in ids:
                pdir=directions@gram[i,u];jp=directions@dG[i,u]
                ix=np.argsort(-abs(pdir))[:4]
                for z in ix:
                    al.append(np.r_[jp[z],-1.,0.,0.]);bl.append(-pdir[z])
                    al.append(np.r_[-jp[z],-1.,0.,0.]);bl.append(pdir[z])
        for j in range(nvar):
            for v in (-1,1):
                row=np.zeros(nvar+3);row[j]=v;row[-1]=-1;al.append(row);bl.append(0.)
        lp=linprog(np.r_[np.zeros(nvar),1.,10.,.00002],A_ub=np.array(al),b_ub=np.array(bl),
                   bounds=[(-3.,3.)]*nvar+[(0,None)]*3,method='highs')
        if not lp.success:break
        dx=lp.x[:nvar];old=merit(st,norm,km);choices=[]
        for step in (1.,.5,.25,.125,.0625):
            st1,n1,k1,_=evaluate(coeff+step*dx)
            choices.append((merit(st1,n1,k1),step))
        val,step=min(choices)
        if val>=old-1e-9:break
        coeff+=step*dx
    terms=[dict(m=m,pol=pol,component=c,coefficients=list(scale*coeff[k*nb:(k+1)*nb])) for k,(m,pol,c) in enumerate(labels)]
    return dict(root=root,left=left,right=right,knots=list(knots),terms=terms)
if __name__=='__main__':
    work=Path(__file__).resolve().parents[1]
    src=work/'exact-geometry-work';sys.path.insert(0,str(work/'resonant-nonlinear-work'))
    from window_fixed_fit import WindowField,FixedReference
    original=WindowField(src);ref=FixedReference(original,768)
    raw=np.load(work/'resonant-nonlinear-work'/'window-fixed01-4.npz')
    base=ReleasedField(original,raw,'n:.88/.966/.015')
    roots=json.loads((src/'target-curvature-roots.json').read_text())
    widths=[(.035,.09),(.16,.23),(.46,.54),(.74,.84),(.94,.99)]
    fields=[]
    for i,(root,(l,r)) in enumerate(zip(roots,widths)):
        fields.append(fit_band(original,ref,base,root,l,r,9,84,81))
        (src/'parabolic-ring-fields.json').write_text(json.dumps(fields,indent=2)+'\n')
