"""Apply both measured whole-annulus shape loads to a C2 ambient deformation free on the entire soft surface."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from broad_profile import H, R, const, mul, lift, smooth
from true_two_ends import solve
from cubic_projected_rolling import annular_levels
from joined_material import member

D0=9.315360609
R0=.93456
A=.12
C=A*A/3
FREQ=np.pi/6
ORDER=7
MODES=[(c,i,j,k) for c in range(3) for i in range(ORDER+1) for j in range(ORDER+1-i)
       for k in range(ORDER+1-i-j) if (i,j,k)[c]>0]
WAVE=np.array([[i,j,k] for c,i,j,k in MODES])*FREQ

def gate(W,L):
    n=len(W);x,y,z=W[:,:,0],W[:,:,1],W[:,:,2]
    ay=y*np.sign(y[:,:1])
    b=(ay-const(H,n))/.6
    wall=lift(b,*smooth(b[:,0]))
    near=np.hypot(x[:,0],z[:,0])<.80
    pole=const(1.,n)
    if np.any(near):
        w=x[near]+1j*z[near];a=w.copy()
        for _ in range(12):
            t=np.conj(a);a=w+C*mul(mul(t,t),t)
        e=ay[near]-const(H+L+.03+R-.003,len(a))-A*(mul(a.real,a.real)-mul(a.imag,a.imag))
        ee=e[:,0]/.7;ex=np.exp(-ee**2)
        hg=lift(e,-np.expm1(-ee**2),2*ee*ex/.7,2*(1-2*ee**2)*ex/.49)
        r2=mul(a.real,a.real)+mul(a.imag,a.imag)
        radial=const(0.,len(a));active=r2[:,0]>.08**2
        if np.any(active):
            p=r2[active];rad=np.sqrt(p[:,0]);r=lift(p,rad,.5/rad,-.25/rad**3)
            rr=(r-const(.08,len(r)))/.62
            radial[active]=lift(rr,*smooth(rr[:,0]))
        pole[near]=radial+mul(const(1.,len(a))-radial,hg)
    return mul(wall,pole)

def tables(X):
    ang=X[:,:,None]*np.arange(ORDER+1)[None,None,:]*FREQ
    return np.cos(ang),np.sin(ang)

def prices(V,L,weights):
    ans=np.zeros((len(weights),len(MODES)))
    for beg in range(0,len(V),8192):
        sub=slice(beg,beg+8192);X=V[sub]
        W=np.zeros((len(X),6,3));W[:,0]=X
        shield=gate(W,L)[:,0]
        co,si=tables(X)
        for c in range(3):
            inds=[l for l,t in enumerate(MODES) if t[0]==c];ids=np.array([MODES[l][1:] for l in inds])
            vals=shield[:,None].copy()
            for axis in range(3):
                vals=vals*((si if c==axis else co)[:,axis,ids[:,axis]])
            for m,g in enumerate(weights):ans[m,inds]+=g[sub,c]@vals
    return ans

def covector_direction(works):
    weight=(1+np.linalg.norm(WAVE,axis=1)**2)**1.5
    p,q=works/weight
    d=p-q
    lam=np.clip(-np.dot(q,d)/max(np.dot(d,d),1.e-300),0.,1.)
    coeff=-(q+lam*d)/weight
    norm=np.sum(abs(coeff))
    if norm<=1.e-16:raise ArithmeticError('two nonpositive works are below machine resolution in this test space')
    coeff/=norm
    slope=works@coeff
    if max(slope)>=0:raise ArithmeticError(('no joint descent',slope))
    return coeff,lam,slope

def direction(W,L,coeff):
    sh=W.shape;X=W.reshape(-1,6,3);D=np.zeros_like(X)
    for beg in range(0,len(X),1536):
        part=X[beg:beg+1536];v=part[:,0];g=gate(part,L)
        ang=v[:,:,None]*np.arange(ORDER+1)[None,None,:]*FREQ
        cs,ss=np.cos(ang),np.sin(ang);fr=FREQ*np.arange(ORDER+1)
        for c in range(3):
            b=[]
            for ax in range(3):
                cv,sv=cs[:,ax],ss[:,ax]
                b.append(np.stack((sv if ax==c else cv,(cv if ax==c else -sv)*fr,
                                    -(sv if ax==c else cv)*fr**2),axis=0))
            cc=np.zeros((ORDER+1,)*3)
            for coef,(axis,i,j,k) in zip(coeff,MODES):
                if axis==c:cc[i,j,k]=coef
            def field(e):
                return np.einsum('ni,nj,nk,ijk->n',b[0][e[0]],b[1][e[1]],b[2][e[2]],cc,optimize=True)
            vv=field([0,0,0]);I=np.eye(3,dtype=int)
            grad=np.stack([field(z) for z in I],axis=1)
            hess=np.zeros((len(part),3,3))
            for i in range(3):
                for j in range(i,3):hess[:,i,j]=hess[:,j,i]=field(I[i]+I[j])
            jets=np.einsum('nd,nid->ni',grad,part);jets[:,0]=vv
            for ell,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
                jets[:,ell]+=np.einsum('ni,nij,nj->n',part[:,i],hess,part[:,j])
            D[beg:beg+len(part),:,c]=mul(g,jets)
    return D.reshape(sh)

def envelope(coeff):
    k=np.linalg.norm(WAVE,axis=1)
    return float(np.sum(abs(coeff))),float(abs(coeff)@(8+k)),float(abs(coeff)@(120+16*k+k*k))

def safety(t,M):
    v,a,b=M
    if t*a>=1:return -1.
    return R0*(1-t*a)**2/(1+t*a+R0*t*b)-.1*(D0+2*t*v)

def focal(W):
    V=W.reshape(-1,6,3);mx=0.;mn=1.
    for start in range(0,len(V),65536):
        s=V[start:start+65536]
        a,b=s[:,1],s[:,2]
        cross=np.cross(a,b);area=np.linalg.norm(cross,axis=1)
        aa=(a*a).sum(axis=1);ab=(a*b).sum(axis=1);bb=(b*b).sum(axis=1)
        quality=area/np.sqrt(aa*bb)
        if np.min(quality)<=1e-12:raise ArithmeticError(('singular chart',quality.min()))
        mn=min(mn,float(quality.min()));n=cross/area[:,None]
        l,m,k=[np.sum(n*s[:,t],axis=1) for t in (3,4,5)]
        hh=(bb*l-2*ab*m+aa*k)/(2*area**2);K=(l*k-m*m)/area**2
        mx=max(mx,float(np.max(abs(hh)+np.sqrt(np.maximum(0.,hh**2-K)))))
    return mx,mn

def lev_report(V,F,u,lev,left,right):
    prices=np.diff(lev)*((2*left[:,1]*left[:,2]+left[:,1]*right[:,2]+right[:,1]*left[:,2]+2*right[:,1]*right[:,2])/6
                       -(left[:,0]**2+left[:,0]*right[:,0]+right[:,0]**2)/3)
    ids=np.array_split(np.arange(len(prices)),10)
    return [float(np.sum(prices[i])) for i in ids]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for j in range(2):
        with np.load(member(root,f'actual-compensated-axial-bracket-inside-the-rolling-cone-{j}.npz')) as d:
            V,F,W,strip,cap=d['V'],d['F'],d['side_six'],d['strip_six'],d['polar_six']
            s=d['s'];L=float(d['L']);u=d['u'];GT=d['G'];T,I=float(d['T']),float(d['I'])
            lev,left,right=d['levels'],d['left'],d['right']
        with np.load(member(root,f'both-actual-world-loads-and-exact-terminal-section-circulations-{j}.npz')) as d:GI=d['G']
        n=len(s);P=(s[1]-s[0])*n
        W6=np.vstack((strip.reshape(-1,6,3),W.reshape(-1,6,3),cap.reshape(-1,6,3)))
        if W6.shape[0]!=len(V) or np.max(abs(W6[:,0]-V))>2e-11:raise ArithmeticError('whole six-jet and previous primal registration mismatch')
        works=prices(V,L,[GT/T,GI/I])
        if j==0:
            coeff,lam,works0=covector_direction(works);M=envelope(coeff);root_t=brentq(lambda t:safety(t,M),0.,.99/M[1])
            guaranteed=np.floor(min(.8*root_t,.00012/M[1])*1e10)/1e10
        D=direction(W6,L,coeff)
        independent=np.array([np.sum(g*D[:,0])/p for g,p in ((GT,T),(GI,I))])
        if np.max(abs(independent-works@coeff))>2e-9:raise ArithmeticError(('world load pullback',independent,works@coeff))
        if max(np.max(abs(D[:n])),np.max(abs(D[-n:])))>2e-9:raise ArithmeticError('physical hard cut jets changed')
        mx0,mn0=focal(W6)
        print('BOTH_REGISTERED_PRIMALS_AND_THE_ALL_SOFT_WORLD_DERIVATIVE',j,json.dumps(dict(parent=[T,I],
              actual_slopes=independent.tolist(),guaranteed=guaranteed,radius_surplus=safety(guaranteed,M),C2_bounds=M,
              mxcurv=mx0,report_bins=lev_report(V,F,u,lev,left,right),physical_C2_peak=np.max(abs(D),axis=(0,2)).tolist())),flush=True)
        np.savez_compressed(out/f'all-soft-continuous-reach-budget-and-both-world-covectors-{j}.npz',
                            coeff=coeff,works=works,slopes=independent,oper=MODES,safe=guaranteed,allocation=lam,M=M,
                            direction_six=D,base_curvature=mx0)
        batch=[guaranteed]+([.12,.04,.012] if j==0 else [winner])
        winner=0.;allrows=[]
        for index,t in enumerate(batch):
            if t<=0:continue
            try:mx,mn=focal(W6+t*D)
            except ArithmeticError as e:allrows.append(dict(t=t,error=str(e)));continue
            # Larger values first face a sampled focal screen before any new PDE solve.
            if t!=guaranteed and mx>max(mx0+.0005,1/.932):
                allrows.append(dict(t=t,curvature_gate=mx,min_quality=mn));continue
            X=V+t*D[:,0]
            val,tr,nu,ad,NG=solve(X,F,n,2*np.pi*H/P)
            nl,ll,rr,rep=annular_levels(X,F,nu);ni=rep['exact_PL_positive_price']
            allrows.append(dict(t=t,T=val,I=ni,q2=tr['wall_m2_abs'],p2=tr['m2_abs'],mx=mx,min_quality=mn,
                                tube_guaranteed=bool(safety(t,M)>=0)))
            if val<T and ni<I:
                if index: winner=t
                if index==0 or winner>0:
                    suffix='guaranteed' if index==0 else 'finite_screen'
                    np.savez_compressed(out/f'whole-free-transition-ambient-physical-trial-{suffix}-{j}.npz',
                        V=X,F=F,W6=W6+t*D,strip_shape=strip.shape,side_shape=W.shape,cap_shape=cap.shape,
                        s=s,L=L,coeff=coeff,t=t,M=M,T=val,I=ni,u=nu,G=NG,adj=ad,levels=nl,left=ll,right=rr)
                if index:break
        print('TRUE_NEW_ALL_SOFT_PHYSICAL_TRIALS_AND_ALL_GREEN_LEVELS',j,json.dumps(allrows),flush=True)
if __name__=='__main__':main()
