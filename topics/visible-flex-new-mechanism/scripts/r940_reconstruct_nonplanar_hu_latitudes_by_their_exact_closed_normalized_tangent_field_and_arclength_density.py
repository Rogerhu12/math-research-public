"""Change a physical compensated cap by integrating closed sphere-valued angular tangents."""
from pathlib import Path
import sys,json,math,importlib.util
import numpy as np
from scipy.optimize import linprog

def spec(f,order):
    m=np.fft.fftfreq(len(f),1/len(f));factor=np.zeros(len(m),complex)
    idx=m!=0;factor[idx]=(1j*m[idx])**order
    return np.fft.ifft(np.fft.fft(f,axis=0)*factor.reshape((-1,)+(1,)*(f.ndim-1)),axis=0).real
def at_angle(f,theta):
    n=len(f);u=np.arange(n)*2*np.pi/n
    if len(theta)==n and np.max(abs(theta-u))<2e-14:return f
    w=np.exp(1j*theta[:,None]*np.fft.fftfreq(n,1/n));ff=np.fft.fft(f,axis=0)/n
    return (w@ff.reshape(n,-1)).real.reshape((len(theta),)+f.shape[1:])
def apply(A,b):return np.einsum('nab,nb...->na...',A,b)
def outer(a,b):return a[:,:,None]*b[:,None,:]
def dA(T,Tp,H,P,d,dp):
    return -(outer(Tp,T)+outer(T,Tp))/d[:,None,None]-H*(dp/d)[:,None,None]
def normalize_jet(v,vr,vrr,vu):
    d=np.linalg.norm(v,axis=1);T=v/d[:,None];P=np.eye(3)-outer(T,T);A=P/d[:,None,None]
    dr=(T*vr).sum(1);du=(T*vu).sum(1);Tr=apply(A,vr);Tu=apply(A,vu)
    Trr=apply(A,vrr)-2*(dr/d)[:,None]*Tr-(Tr*Tr).sum(1)[:,None]*T
    drr=(T*vrr+Tr*vr).sum(1)
    return T,Tr,Trr,Tu,d,dr,drr,du,A,P

def normalized_parameter_jets(data,vec):
    T,Tr,Trr,Tu,d,dr,drr,du,A,P=data;B,Br,Brr,Bu=vec
    Ar=dA(T,Tr,A,P,d,dr);Au=dA(T,Tu,A,P,d,du)
    H1=outer(Tr,T)+outer(T,Tr)
    Arr=-(outer(Trr,T)+2*outer(Tr,Tr)+outer(T,Trr))/d[:,None,None]
    Arr+=2*H1*(dr/d**2)[:,None,None]+A*(2*(dr/d)**2-drr/d)[:,None,None]
    return np.array([apply(A,B),apply(Ar,B)+apply(A,Br),
        apply(Arr,B)+2*apply(Ar,Br)+apply(A,Brr),apply(Au,B)+apply(A,Bu)])

class Circles:
    def __init__(self,F,base,rad,parent,mesh=97):
        self.F=F;self.base=base;self.rad=rad;self.parent=parent;self.n=mesh;self.cache={};self.full={}
        self.tags=[(k,typ,phase,j) for k in range(1,5) for typ in range(3) for phase in range(2) for j in range(7)]
        self.angular=len(self.tags);self.num=self.angular+21
    def ring_base(self,r):
        if r in self.cache:return self.cache[r]
        u=np.arange(self.n)*2*np.pi/self.n;w=self.F.Fields(self.rad,[r],u,25,8).world(self.parent,False)
        X,Xr,Xu,Xrr,Xru,Xuu=w;Xrru=spec(Xrr,1)
        s=np.linalg.norm(Xu,axis=1);T=Xu/s[:,None];sr=(T*Xru).sum(1);su=(T*Xuu).sum(1)
        srr=(T*Xrru).sum(1)+((Xru*Xru).sum(1)-sr*sr)/s
        Tr=(Xru-T*sr[:,None])/s[:,None];Tu=(Xuu-T*su[:,None])/s[:,None]
        Trr=(Xrru-T*srr[:,None]-2*Tr*sr[:,None])/s[:,None]
        b=self.base.profile_kernel(13,np.asarray([r]),.078,.985)
        coeff=np.zeros((4,self.n,3,self.angular))
        if r>.078 and r<.985:
            for i,(k,t,p,j) in enumerate(self.tags):
                f,df=(np.sin(k*u),k*np.cos(k*u)) if p else (np.cos(k*u),-k*np.sin(k*u))
                coeff[:, :,t,i]=[b[0][0,j]*f,b[1][0,j]*f,b[2][0,j]*f,b[0][0,j]*df]
        data=(w,s,sr,srr,su,T,Tr,Trr,Tu,coeff)
        if len(self.cache)<195:self.cache[r]=data
        return data
    def ring(self,r,c,der):
        w,s,sr,srr,su,T0,Tr0,Trr0,Tu0,B=self.ring_base(r)
        if not (.078<r<.985):
            return (w,np.zeros((*w.shape,len(c)))) if der else w
        if r not in self.full or self.full[r][0]!=c.tobytes():self.full[r]=(c.tobytes(),{})
        memo=self.full[r][1]
        # Keep only zeroth-order arrays in the persistent cache.
        if not der and 0 in memo:return memo[0]
        V,Vr,Vrr,Vu=B@c[:self.angular]
        init=normalize_jet(T0+V,Tr0+Vr,Trr0+Vrr,Tu0+Vu)
        z,rawr,rawrr,rawu=init[:4];eta=np.mean(z-T0,axis=0)
        if der:B=normalized_parameter_jets(init,B)
        for i in range(14):
            h=z-eta;d=np.linalg.norm(h,axis=1)
            if d.min()<.1:raise ArithmeticError('tangent normalization near its origin')
            T=h/d[:,None];P=np.eye(3)-outer(T,T);A=P/d[:,None,None]
            H=(s[:,None,None]*A).mean(0);res=(s[:,None]*T).mean(0)
            e=np.linalg.solve(H,res);eta+=e
            if np.linalg.norm(e)<4.e-15:break
        h=z-eta;d=np.linalg.norm(h,axis=1);T=h/d[:,None];P=np.eye(3)-outer(T,T);A=P/d[:,None,None]
        H=(s[:,None,None]*A).mean(0)
        if np.linalg.eigvalsh(H)[0]<.04*s.mean() or np.max(abs((s[:,None]*T).mean(0)))>4e-14*s.mean():raise ArithmeticError('unresolved median and closure')
        etar=np.linalg.solve(H,(sr[:,None]*T+s[:,None]*apply(A,rawr)).mean(0));zr=rawr-etar
        Tr=apply(A,zr);dr=(T*zr).sum(1)
        rr0=apply(A,rawrr)-2*(dr/d)[:,None]*Tr-(Tr*Tr).sum(1)[:,None]*T
        etarr=np.linalg.solve(H,(srr[:,None]*T+2*sr[:,None]*Tr+s[:,None]*rr0).mean(0))
        T,Tr,Trr,Tu,d,dr,drr,du,A,P=normalize_jet(h,zr,rawrr-etarr,rawu)
        v=s[:,None]*T;vr=sr[:,None]*T+s[:,None]*Tr
        vrr=srr[:,None]*T+2*sr[:,None]*Tr+s[:,None]*Trr
        znew=np.array([w[0].mean(0)+spec(v,-1),w[1].mean(0)+spec(vr,-1),v,
                       w[3].mean(0)+spec(vrr,-1),vr,su[:,None]*T+s[:,None]*Tu])
        b0,b1,b2=[v[0] for v in self.base.profile_kernel(13,np.asarray([r]),.078,.985)]
        center=c[self.angular:].reshape(7,3)
        znew[0]+=b0@center;znew[1]+=b1@center;znew[3]+=b2@center
        if not der:memo[0]=znew;return znew
        BR,B1,B2,BU=B
        Ar=dA(T,Tr,A,P,d,dr);Au=dA(T,Tu,A,P,d,du)
        J1=outer(Tr,T)+outer(T,Tr)
        Arr=-(outer(Trr,T)+2*outer(Tr,Tr)+outer(T,Trr))/d[:,None,None]
        Arr+=2*J1*(dr/d**2)[:,None,None]+A*(2*(dr/d)**2-drr/d)[:,None,None]
        sA=s[:,None,None]*A;As1=sr[:,None,None]*A+s[:,None,None]*Ar
        As2=srr[:,None,None]*A+2*sr[:,None,None]*Ar+s[:,None,None]*Arr
        ec=np.linalg.solve(H,apply(sA,BR).mean(0));bc=BR-ec
        e1=np.linalg.solve(H,(apply(As1,bc)+apply(sA,B1)).mean(0));bb1=B1-e1
        e2=np.linalg.solve(H,(apply(As2,bc)+2*apply(As1,bb1)+apply(sA,B2)).mean(0));bb2=B2-e2
        tv=apply(A,bc);tvr=apply(Ar,bc)+apply(A,bb1)
        tvrr=apply(Arr,bc)+2*apply(Ar,bb1)+apply(A,bb2);tvu=apply(Au,bc)+apply(A,BU)
        bv=s[:,None,None]*tv;br=sr[:,None,None]*tv+s[:,None,None]*tvr
        brr=srr[:,None,None]*tv+2*sr[:,None,None]*tvr+s[:,None,None]*tvrr
        dout=np.array([spec(bv,-1),spec(br,-1),bv,spec(brr,-1),br,su[:,None,None]*tv+s[:,None,None]*tvu])
        dc=np.zeros((6,self.n,3,21))
        for at,b in ((0,b0),(1,b1),(3,b2)):dc[at]=np.einsum('ij,k->ikj',np.eye(3),b).reshape(3,21)[None]
        return znew,np.concatenate((dout,dc),axis=3)
    def Fields(self,rad,rings,angles,n,k):
        rr=list(map(float,rings));theta=np.asarray(angles)
        class View:
            def world(_,c,der):
                rows=[self.ring(r,c,der) for r in rr]
                def interp(w):return np.array([at_angle(f,theta) for f in w])
                if not der:return np.concatenate([interp(w) for w in rows],axis=1)
                return tuple(np.concatenate([interp(w[i]) for w in rows],axis=1) for i in (0,1))
        return View()

def inverse_circle(s,v):
    n=len(s);ell=s.mean();m=np.fft.fftfreq(n,1/n);f=np.fft.fft(s)/n
    q=np.zeros(n,complex);q[1:]=f[1:]/(1j*m[1:]);u=np.arange(n)*2*np.pi/n
    raw=ell*u+spec(s,-1)-spec(s,-1)[0]
    targ=np.asarray(v)%(2*np.pi)
    x=np.interp(targ,np.r_[raw/ell,2*np.pi],np.r_[u,2*np.pi])
    for k in range(4):
        e=np.exp(1j*x[:,None]*m);x-=(ell*x+np.real((e-1)@q)-ell*targ)/np.real(e@f)
    return x

def quantities(z,clock):
    s,ell,drift=clock;X,R,T,RR,RT,TT=z
    h=(R*T).sum(1)/s
    return (R*R).sum(1)-h*h,h+drift

class Price:
    def __init__(self,W,rad,rho):
        self.W=W;self.rad=rad;self.rho=rho;self.base={}
    def data(self,r,phi):
        key=(r,phi)
        if key in self.base:return self.base[key]
        w,s,sr,*_=self.W.ring_base(r)
        ell=s.mean();u=np.arange(len(s))*2*np.pi/len(s)
        arc=ell*u+spec(s,-1)-spec(s,-1)[0];ar=sr.mean()*u+spec(sr,-1)-spec(sr,-1)[0]
        clock=(s,ell,sr.mean()*arc/ell-ar)
        S,W=quantities(w,clock);old_u=inverse_circle(s,arc/ell-phi)
        So,Wo=at_angle(S,old_u),at_angle(W,old_u)
        self.base[key]=clock,So,Wo
        return self.base[key]
    def ring(self,r,phi,c,der=False):
        data=self.W.ring(r,c,der);z,b=data if der else (data,None)
        clock,S0,W0=self.data(r,phi);s,ell,_=clock
        X,R,T,RR,RT,TT=z;S,W=quantities(z,clock);dw=W-W0;q=np.sqrt(S0)
        A=(S+dw*dw)/S0;U=dw/q
        g=np.ones((len(s),2,2));g[:,0,0]=A;g[:,1,0]=g[:,0,1]=U
        eig,V=np.linalg.eigh(g);N=np.cross(R,T);N/=np.linalg.norm(N,axis=1)[:,None]
        D=np.stack((R,T),axis=1);G=D@D.swapaxes(1,2);Hi=np.linalg.inv(np.linalg.cholesky(G))
        sec=np.stack((RR,RT,TT),axis=1);bmat=np.einsum('nki,ni->nk',sec,N)[:,[0,1,1,2]].reshape(-1,2,2)
        kk,E=np.linalg.eigh(Hi@bmat@Hi.swapaxes(1,2));E=Hi.swapaxes(1,2)@E
        vals=np.array([abs(eig-1).max(),self.rho*abs(kk).max(),N[:,2].min(),(.315-X[:,2]).min(),np.linalg.norm(X[:,:2],axis=1).max()])
        if not der:return vals
        # The old angular speed and its entire radial derivative are fixed by construction.
        h=(R*T).sum(1)/s;dot=lambda a,ba:np.einsum('ni,nij->nj',a,ba)
        dh=(dot(T,b[1])+dot(R,b[2]))/s[:,None];dS=2*(dot(R,b[1])-h[:,None]*dh)
        dA=(dS+2*dw[:,None]*dh)/S0[:,None];dU=dh/q[:,None]
        em=[];fm=[]
        for j,si in ((0,-1.),(1,1.)):
            gval=si*(eig[:,j]-1);ix=np.argsort(-gval)[:5];v=V[ix,:,j]
            em.extend(zip(gval[ix],si*(v[:,0,None]**2*dA[ix]+2*v.prod(1)[:,None]*dU[ix])))
            fval=si*self.rho*kk[:,j];ix=np.argsort(-fval)[:4];v=E[ix,:,j]
            vv=np.c_[v[:,0]**2,2*v.prod(1),v[:,1]**2];acc=np.einsum('ni,nik->nk',vv,sec[ix])
            ga=np.linalg.solve(G[ix],(D[ix]@acc[:,:,None]))[:,:,0]
            second=np.einsum('ni,inck->nck',vv,b[3:,ix])-np.einsum('ni,inck->nck',ga,b[1:3,ix])
            first=np.einsum('ni,inck->nck',v,b[1:3,ix]);wt=np.einsum('ni,nic->nc',v,D[ix])
            dk=dot(N[ix],second)-2*kk[ix,j,None]*dot(wt,first)
            fm.extend(zip(fval[ix],si*self.rho*dk))
        return vals,em,fm
    def several(self,c,phi,rr):
        vals=np.stack([self.ring(float(r),phi,c) for r in rr])
        return np.r_[vals[:,:2].max(0),vals[:,2:4].min(0),vals[:,4].max()],rr[np.argmax(vals[:,:2],axis=0)]
    def marks(self,coef,phi,M,grad=False):
        u=np.arange(13)*2*np.pi/13;rr=(.025,.10,.21,.34,.46,.54,.67,.77,.88,.97,1.04)
        def eval_one(c,p,sg,der):
            arr=[];jj=[]
            rot=np.array([[np.cos(p),np.sin(p),0.],[-np.sin(p),np.cos(p),0.],[0.,0.,-1.]])
            for r in rr:
                s=self.W.ring_base(r)[1];v=inverse_circle(s,u+p);z=self.W.ring(r,c,der)
                f,b=z if der else (z,None);pos=at_angle(f[0],v)@rot.T;pos[:,2]+=.315;arr.append(sg*pos)
                if der:jj.append(sg*np.einsum('ij,njk->nik',rot,at_angle(b[0],v)))
            return np.vstack(arr),np.vstack(jj) if der else None
        C=len(coef[0]);zero=np.zeros(C);sa=[eval_one(zero,0.,sig,False)[0] for sig in (1.,-1.)]
        end=[eval_one(c,p,sig,grad) for c,p,sig in zip(coef,phi,(1.,-1.))]
        fixed=np.c_[1.06*np.cos(u),1.06*np.sin(u),np.full(len(u),.315)];fixed=np.vstack((fixed,-fixed))
        X=np.vstack((*sa,fixed));Y=np.vstack((end[0][0],end[1][0],fixed));records=M.optimize_signed_marks(X,Y,steps=12)
        val={k:v['rms_lower'] for k,v in records.items()}
        if not grad:return val
        sign=min(val,key=val.get);w=records[sign]['weights'];x=X-w@X;y=Y-w@Y;U,e,V=np.linalg.svd((w[:,None]*x).T@y)
        R=(U*np.array([1,1,sign*np.linalg.det(U@V)]))@V;z=y-x@R
        n=len(sa[0]);d=[]
        for j,b in enumerate(end):
            sl=slice(n*j,n*(j+1));d.append(np.einsum('n,ni,nic->c',w[sl],z[sl],b[1])/max(val[sign],1e-12))
        return val,np.concatenate(d)


def latitude_velocity_check(price,r,phase,c):
    w=price.W.ring(r,c,False);u,rdir,t,_,ru,tt=w
    (s,ell,drift),H,Wo=price.data(r,phase)
    _,_,sr,*_=price.W.ring_base(r)
    raw=t/s[:,None];rawu=(tt-raw*np.einsum('ij,ij->i',raw,tt)[:,None])/s[:,None]
    k=np.linalg.norm(rawu,axis=1);h=Wo-drift;hu=spec(h,1)
    n=len(s);i=np.arange(n)[:,None];j=i+np.arange(1,n+1)[None]
    def integral(v):
        v=.5*(v+np.roll(v,-1))*2*np.pi/n;a=np.r_[0.,np.cumsum(np.tile(v,2))]
        return a[j]-a[i]
    root=np.sqrt(H);eps=1e-6
    arc=abs(h[j%n]-h[i]-integral(sr))-np.sqrt(1+eps)*integral(root*k)-eps*(root[j%n]+root[i])
    out=dict(trapezoid_arc_excess=float(np.max(arc)),minimum_turn_rate=float(k.min()))
    if k.min()<1.e-9:return out
    e=rawu/k[:,None];nrm=np.cross(raw,e);h1=(hu-sr)/k;disc=H-h1*h1
    sg=np.where(np.einsum('ij,ij->i',rdir,nrm)>=0,1.,-1.)
    V=h[:,None]*raw+h1[:,None]*e+(sg*np.sqrt(np.maximum(0.,disc)))[:,None]*nrm
    err=(rdir-rdir.mean(0))-(V-V.mean(0))
    d=np.linalg.norm(err,axis=1)/root
    out.update(minimum_signed_square=float(disc.min()),velocity_difference=float(d.max()),
       velocity_center_correction=(V.mean(0)-rdir.mean(0)).tolist(),
       local_sign_switches=int(np.count_nonzero(sg!=np.roll(sg,1))))
    return out

def main(inputs):
    fs,ps,cs,bs,ds,ks,ms,chiral,parent,radial,out=map(Path,inputs)
    def mod(p,n):
        s=importlib.util.spec_from_file_location(n,p);v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v
    F0,P,C,B,D,K,M,Ch=[mod(p,n) for p,n in zip((fs,ps,cs,bs,ds,ks,ms,chiral),'FPCBDKMZ')]
    rad=D.reference(F0,P,C,B,radial);F=Ch.instrument(F0)
    pf=next(parent.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    rec=json.loads(pf.read_text());it=len(rec['records'])
    initial=np.load(pf.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%it))['coefficient']
    p,q=rec['registered_phases'];endphi=np.array([p,p-q]);out.mkdir(parents=True,exist_ok=True)
    W=Circles(F,F0,rad,initial,73);A=Price(W,rad,.2774474)
    WW=Circles(F,F0,rad,initial,137);AA=Price(WW,rad,.2774474)
    times=np.linspace(0.,1.,5);co=np.zeros((len(times),2,W.num));records=[]
    cr=np.unique(np.r_[.002,.04,rad.breaks,np.linspace(.078,.985,20),.1229,.7508,.9633,1.057])
    fine=np.unique(np.r_[.0012,.017,.04,rad.breaks,np.linspace(.078,.985,40),.1202,.7467,.9573,1.058])
    v=.0014*np.sin(np.arange(W.num)*.757);v[-21:]=.0004*np.cos(np.arange(21)*1.237)
    dr=np.cos(.37*np.arange(W.num));dr/=np.linalg.norm(dr);r=.442;eps=2e-6
    zz,grad=W.ring(r,v,True);t=W.ring(r,v+eps*dr,False);u=W.ring(r,v-eps*dr,False)
    ferr=np.max(abs((t-u)/(2*eps)-grad@dr)/(1+abs(grad@dr)),axis=(1,2))
    if max(ferr)>8e-7:raise ArithmeticError(('all six finite median tangent jets',ferr.tolist()))
    zero=co[0,0];parent0=WW.ring(r,zero,False);base=F.Fields(rad,[r],np.arange(137)*2*np.pi/137,25,8).world(initial,False)
    if np.max(abs(base-parent0)/(1+abs(base)))>2e-10:raise ArithmeticError('literal parent reconstruction')
    speed=np.max(abs(np.linalg.norm(zz[2],axis=1)-W.ring_base(r)[1]))
    print('SPHERE-TANGENT MEDIAN ALL SIX VARIATIONS',ferr.tolist(),speed,'MATERIAL ANGLE UNCHANGED',flush=True)
    def report(steps):
        rows=[];zero=co[0,0]
        for t in steps:
            j=min(len(times)-2,np.searchsorted(times,t,'right')-1);a=(t-times[j])/(times[j+1]-times[j]);pair=(1-a)*co[j]+a*co[j+1]
            two=[AA.several(q,float(t*ph),fine)[0] for q,ph in zip(pair,endphi)]
            rows.append([float(t),*[x.tolist() for x in two]])
        return rows
    def save():
        np.savez_compressed(out/('time-varying-hu-disk-tangent-fields-%02d.npz'%len(records)),times=times,coef=co)
        (out/'whole-hu-sphere-with-one-frozen-initial-form-and-changing-physical-caps.json').write_text(json.dumps(dict(
          parent=pf.name,changed_knots=records,endpoint_marks=AA.marks(co[-1],endphi,M),phases=endphi.tolist(),
          six_direction_errors=ferr.tolist(),angular_speed_error=float(speed),radius=.2774474),indent=2))
    save();print('FIXED INITIAL METRIC COMPLETE PARENT',report(times),flush=True)
    for epoch in range(4):
        for j in (4,3,2,1):
            phi=times[j]*endphi;old=co[j].copy();truth=[AA.several(c,ang,fine) for c,ang in zip(old,phi)]
            before=max(z[0][0] for z in truth);marks=AA.marks(old,phi,M) if j==4 else {}
            rr=np.unique(np.r_[cr,*[y for val,y in truth]])
            nr=W.num;cons=[];bounds=[]
            for side,(c,ang) in enumerate(zip(old,phi)):
                for rr0 in rr:
                    _,er,fr=A.ring(float(rr0),ang,c,True)
                    for rows,metric in ((er,True),(fr,False)):
                        for val,d in rows:
                            v=np.zeros(2*nr+1);v[side*nr:side*nr+nr]=d
                            if metric:v[-1]=-1.
                            cons.append(v);bounds.append(-val if metric else max(.996,max(y[0][1] for y in truth)-.0002)-val)
            if j==4:
                ww,g=A.marks(old,phi,M,True);cons.append(np.r_[-g,0]);bounds.append(.00025*min(ww.values()))
            sol=linprog(np.r_[np.zeros(2*nr),1.],A_ub=cons,b_ub=bounds,
                bounds=([(-.009,.009)]*(nr-21)+[(-.008,.008)]*21)*2+[(0,None)],method='highs')
            if not sol.success:continue
            for power in range(8):
                gain=2.**-power;new=old+gain*sol.x[:-1].reshape(2,nr)
                # Positive angular chart throughout the interpolated coefficient segment.
                amp=np.linalg.norm(np.sum(np.max(abs(new[:,:-21].reshape(2,4,3,2,7)),axis=-1),axis=(1,3)),axis=-1)
                if max(amp)>.52:continue
                fine1=[AA.several(c,ang,fine)[0] for c,ang in zip(new,phi)]
                val=max(k[0] for k in fine1);focus=max(k[1] for k in fine1)
                if val>=before-1e-5 or focus>max(1.,max(z[0][1] for z in truth))+.00001:continue
                if min(k[2] for k in fine1)<.04 or min(k[3] for k in fine1)<.278 or max(k[4] for k in fine1)>1.0600000001:continue
                mark=AA.marks(new,phi,M) if j==4 else {}
                if mark and min(mark.values())<.997*min(marks.values()):continue
                co[j]=new;records.append(dict(epoch=epoch,time=float(times[j]),gain=gain,old_error=before,upper_lower=[a.tolist() for a in fine1],marked=mark))
                save();print('CHANGED COMPLETE PHYSICAL TIME PAIR',records[-1],flush=True);break
    vel=[]
    for t in times:
        it=int(np.argmin(abs(times-t)))
        for side,ph in enumerate(endphi):
            for r in (.1229,.291,.442,.615,.7508,.9633):
                vel.append(dict(t=float(t),side=side,r=r,**latitude_velocity_check(AA,r,float(t*ph),co[it,side])))
    (out/'closed-latitude-radial-velocity-and-angle-arc-checks.json').write_text(json.dumps(vel))
    print('ARC NECESSITY CHECK, MINIMUM SIGNED SQUARE, RAW VELOCITY DISCREPANCY',
          max(v['trapezoid_arc_excess'] for v in vel),min(v.get('minimum_signed_square',0) for v in vel),
          max(v.get('velocity_difference',0) for v in vel),flush=True)
    unseen=np.unique(np.r_[times,.039,.142,.297,.486,.641,.829,.947,(times[:-1]+times[1:])/2])
    result=report(unseen)
    (out/'independent-time-grid-of-the-nonplanar-tangent-hu-movie.json').write_text(json.dumps(result))
    print('INDEPENDENT COMPLETE MOVIE PEAK',np.max(np.array([[q[1][0],q[2][0],q[1][1],q[2][1]] for q in result]),axis=0).tolist(),flush=True)
if __name__=='__main__':main(sys.argv[1:])
