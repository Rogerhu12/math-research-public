"""A complete material disk meeting the true geodesic rim in both derivatives at every phase.

The whole cap is a polynomial in Cartesian disk coordinates away from a compact
Seeley collar. The parent strip is evaluated at the original material foot,
including both true reflections. All shape controls vanish through order two at the rim.
"""
import json
import sys
import time
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
import r940_develop_the_explicit_helical_return_of_both_true_translation_rims_and_certify_the_fixed_material_domain_over_the_whole_bending_parameter as hel

native=hel.soft
W=.15
H=5.89
S=6.
delta=.048
nodes,weights=np.polynomial.legendre.leggauss(18)
def sc(x,v):
    return np.asarray(x)[...,None]*v

class Rim:
    def __init__(self,lam):
        self.lam=lam
        self.h=hel.Helix(lam,W,H)
        self.hard=float(native.disk.planar_generator(np.array(native.YLIM),.85,.3,.004/.3*native.P)[0])
        self.quarter=self.hard+H
        self.scale=4*self.quarter/(2*np.pi)

    def jet(self,s,theta):
        s,theta=np.broadcast_arrays(np.asarray(s),np.asarray(theta))
        s=s.ravel();ell=(self.scale*theta.ravel())%(4*self.quarter)
        idx=np.minimum(3,(ell/self.quarter).astype(int))
        ell-=idx*self.quarter
        rev=idx%2==1
        ell=np.where(rev,self.quarter-ell,ell)
        h=self.h;theta_sign=np.where(rev,-1.,1.)
        X=np.empty((len(s),3));Ts=X.copy();Tw=X.copy();N=X.copy()
        k=np.zeros(len(s));u=np.zeros(len(s));e=ell-self.hard
        hard=e<=0;pre=(~hard)&(e<=h.first-s*h.U)
        arc=(~hard)&(~pre)&(e<=h.first+h.length-s*h.U)
        end=~(hard|pre|arc)
        if np.any(hard):
            ellhard=ell[hard];y=ellhard.copy()
            for j in range(3):
                width,_,dy,*_=native.disk.planar_generator(y,.85,.3,.004/.3*native.P)
                y+=(ellhard-width)/dy
            C,T,n,B,kk,_=native.native(y,self.lam)
            X[hard]=C+sc(s[hard],B);Ts[hard]=B;Tw[hard]=T;N[hard]=n;k[hard]=kk
        if np.any(pre):
            X[pre]=h.start+sc(s[pre],-h.H0)+sc(e[pre],h.T0)
            Ts[pre]=-h.H0;Tw[pre]=h.T0;N[pre]=-h.D0
        axis=-h.H0-h.U*h.T0
        if np.any(arc):
            target=e[arc]-h.first+s[arc]*h.U
            vl=np.zeros(len(target));vr=np.ones(len(target))
            for j in range(47):
                v=(vl+vr)/2;th=h.angle*(1-np.cos(np.pi*v))/2
                small=h.om*th/hel.RATE+hel.EXTRA*v<target
                vl=np.where(small,v,vl);vr=np.where(small,vr,v)
            v=(vr+vl)/2;th=h.angle*(1-np.cos(np.pi*v))/2
            q=v[:,None]*(1+nodes)/2
            tq=h.angle*(1-np.cos(np.pi*q))/2
            ci=h.om/hel.RATE*np.sin(th)+hel.EXTRA*v/2*(np.cos(tq)@weights)
            si=h.om/hel.RATE*(1-np.cos(th))+hel.EXTRA*v/2*(np.sin(tq)@weights)
            T,n,B,kk,_=h.frame(v)
            X[arc]=h.start+sc(h.first+(h.U*h.U*target+ci)/h.om**2,h.T0)+sc(h.U*(target-ci)/h.om**2,h.H0)+sc(si/h.om,h.D0)+sc(s[arc],axis)
            Ts[arc]=B;Tw[arc]=T;N[arc]=n;k[arc]=kk;u[arc]=-h.U
        if np.any(end):
            Tend,nend,Bend,*_=h.frame(np.ones(1))
            X[end]=h.start+h.first*h.T0+h.move+sc(s[end],axis)+sc(e[end]-h.first-h.length+s[end]*h.U,native.ZDOWN)
            Ts[end]=Bend;Tw[end]=Tend;N[end]=nend
        frame=np.stack([X,Ts,Tw,sc(k*u*u,N),sc(-k*u,N),sc(k,N)])
        mirror=np.ones((len(s),3));mirror[idx>=2,1]=-1;zsign=(idx==1)|(idx==2);mirror[zsign,2]=-1
        frame*=mirror
        frame[0,zsign,2]+=2*native.disk.HEIGHT
        frame[2]*=theta_sign[:,None]*self.scale
        frame[4]*=theta_sign[:,None]*self.scale
        frame[5]*=self.scale**2
        return frame

def poly(p,r,d):
    fact=np.ones_like(p,dtype=float)
    for i in range(d):fact*=p-i
    return np.where(p>=d,r[:,None]**np.maximum(p-d,0)[None,:]*fact,0.)

class Cap:
    def __init__(self,lam,count,modes):
        self.rim=Rim(lam);self.modes=modes
        w=self.rim.jet(np.full(count,W),2*np.pi*np.arange(count)/count)
        self.co=np.fft.rfft(w[[0,1,3]],axis=1)[:,:modes+1]/count
        self.co[:,1:]*=2
        k=np.arange(modes+1)[:,None]
        C,B,A=self.co
        d=(-S*B-k*C)/2
        e=(S*S*A-k*(k-1)*C-(4*k+2)*d)/8
        self.power=[C-d+e,d-2*e,e]
    def harmonic(self,r,t,ir,it):
        ks=np.arange(self.modes+1)
        return sum((poly(ks+2*j,r,ir)*np.exp(1j*t[:,None]*ks)*(1j*ks)**it)@c for j,c in enumerate(self.power)).real
    def approx(self,r,t,ir,it):
        ks=np.arange(self.modes+1);m=np.exp(1j*t[:,None]*ks)*(1j*ks)**it
        C,B,A=[(m@c).real for c in self.co]
        L=S*(1-r)
        if ir==0:return C+sc(L,B)+sc(L*L/2,A)
        if ir==1:return -S*(B+sc(L,A))
        return S*S*A
    def jet(self,r,theta):
        r,t=np.broadcast_arrays(np.asarray(r),np.asarray(theta));r=r.ravel();t=t.ravel()
        orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        buf=np.stack([self.harmonic(r,t,*o) for o in orders])
        rho=S*(1-r);inside=rho<delta
        if np.any(inside):
            v=rho[inside]/delta;rr=r[inside];tt=t[inside]
            gate=1-10*v**3+15*v**4-6*v**5
            dr=S/delta*30*v**2*(1-v)**2
            drr=-(S/delta)**2*60*v*(1-v)*(1-2*v)
            diff=np.zeros((6,len(v),3))
            for j,weight in ((1,6),(2,-8),(3,3)):
                f=self.rim.jet(W-j*rho[inside],tt)
                diff+=weight*f*np.array([1,S*j,1,(S*j)**2,S*j,1])[:,None,None]
            diff-=np.stack([self.approx(rr,tt,*o) for o in orders])
            buf[:,inside]+=gate[None,:,None]*diff
            buf[1,inside]+=sc(dr,diff[0]);buf[3,inside]+=sc(2*dr,diff[1])+sc(drr,diff[0])
            buf[4,inside]+=sc(dr,diff[2])
        return buf

class Modes:
    def __init__(self,degree,radial):
        self.list=[(m,j,sz) for m in range(degree+1) for j in range(radial) for sz in range(1+int(m>0))]
    def jet(self,r,t):
        # r^m cos(m theta) and r^m sin(m theta) are smooth Cartesian harmonic polynomials.
        rows=[]
        for ir,it in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            cols=[]
            for m,j,sz in self.list:
                power=np.array([m+2*j+2*k for k in range(4)])
                radial=poly(power,r,ir)@np.array([1.,-3,3,-1])
                ph=np.exp(1j*m*t)*(1j*m)**it
                cols.append(radial*(ph.imag if sz else ph.real))
            rows.append(np.stack(cols,axis=1))
        return np.stack(rows)

def design(n,m,phase):
    # Includes the actual collar, separate annular rims, and samples approaching the smooth pole.
    inside=np.linspace(.005,.989,n)
    radii=np.unique(np.r_[inside,1-delta/S*np.linspace(.005,1.0,9),1.])
    r,t=np.meshgrid(radii,2*np.pi*(np.arange(m)+phase)/m,indexing='ij')
    return r.ravel(),t.ravel()

def fundamental(W):
    T=W[1:3].transpose(1,0,2);G=T@T.swapaxes(-1,-2)
    n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1);n/=np.maximum(area,1e-15)[:,None]
    II=np.stack([np.einsum('ij,ij->i',n,h) for h in W[3:]],axis=1)
    II=II[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.cholesky(G);Li=np.linalg.inv(L)
    K,V=np.linalg.eigh(Li@II@Li.swapaxes(1,2))
    V=Li.swapaxes(1,2)@V
    return T,G,n,area,II,K,V

def compose(base,B,co):
    return np.stack([w+b@co for w,b in zip(base,B)])
def full_metrics(base,bb,co):
    ww=[compose(w,bb,c) for w,c in zip(base,co)];gg=[fundamental(w) for w in ww]
    G=np.stack([a[1] for a in gg]);L=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
    err=np.linalg.eigvalsh(L[None]@G@L.swapaxes(1,2)[None])-1
    return ww,gg,err,L

class Family:
    def __init__(self,phases,coeff,scale=6.):
        global S
        S=float(scale);order=np.argsort(phases)
        self.phase=np.asarray(phases)[order];self.coeff=np.asarray(coeff)[order];self.basis=Modes(10,3)
    def at(self,lam):
        if not self.phase[0]<=lam<=self.phase[-1]:raise ValueError('phase outside the closed family')
        j=min(len(self.phase)-2,max(0,np.searchsorted(self.phase,lam,side='right')-1))
        w=(lam-self.phase[j])/(self.phase[j+1]-self.phase[j]);w=w**3*(10+w*(-15+6*w))
        return Cap(lam,1024,52),self.coeff[j]*(1-w)+self.coeff[j+1]*w
    def jet(self,lam,r,t):
        cap,c=self.at(lam);r,t=np.broadcast_arrays(np.asarray(r),np.asarray(t));r=r.ravel();t=t.ravel()
        return compose(cap.jet(r,t),self.basis.jet(r,t),c)

def pole_jet(cap,basis,co):
    a,b,_=cap.power
    f=np.array([a[0].real,a[1].real,-a[1].imag,2*(a[2].real+b[0].real),-2*a[2].imag,2*(b[0].real-a[2].real)])
    for c,(m,j,sz) in zip(co,basis.list):
        if m==0 and j==0:f[0]+=c
        if m==1 and j==0:f[1+sz]+=c
        if m==0 and j<2:
            radial=-3 if j==0 else 1
            f[3]+=2*radial*c;f[5]+=2*radial*c
        if m==2 and j==0:
            if sz:f[4]+=2*c
            else:f[3]+=2*c;f[5]-=2*c
    return f[:,None,:]

def profile(base,bb,co,r,t,angscale):
    ww,gg,err,L=full_metrics(base,bb,co)
    return dict(gram=float(abs(err).max()),curvature=float(max(abs(a[5]).max() for a in gg)),
                min_area=float(min((a[3]/(r*S*angscale)).min() for a in gg)))
def chosen_modes(basis):
    return [(q,a) for q,(m,j,sz) in enumerate(basis.list) for a in range(3) if
            (a==0 and m%2==0 and sz==0) or (a==1 and m%2==1 and sz==1) or (a==2 and m%2==1 and sz==0)]
def fourier_coordinates(g):
    return np.stack([g[:,0,0],np.sqrt(2)*g[:,0,1],g[:,1,1]],axis=1)

def optimization_direction(base,B,co,r,basis):
    from scipy.linalg import lstsq
    ww,fields,E,Li=full_metrics(base,B,co);nt=len(ww);columns=chosen_modes(basis)
    J=[];res=[];blocks=[];bend=[];br=[]
    size=len(columns);ids=np.array([row[0] for row in columns]);axes=np.array([row[1] for row in columns])
    for i,(W0,field) in enumerate(zip(ww,fields)):
        T,G,n,area,II,K,V=field
        wt=Li@T;bt=Li@B[1:3].transpose(1,0,2)
        D=np.empty((len(r),3,size))
        D[:,0]=2*bt[:,0,ids]*wt[:,0,axes]
        D[:,1]=np.sqrt(2)*(bt[:,0,ids]*wt[:,1,axes]+bt[:,1,ids]*wt[:,0,axes])
        D[:,2]=2*bt[:,1,ids]*wt[:,1,axes]
        blocks.append(D)
        for side in (0,1):
            # Local eigenvector used only to propose a control. Both nonlinear eigenvalues are reevaluated.
            sel=np.unique(np.r_[np.argsort(abs(K[:,side]))[-24:],
                                np.where(r<.985)[0][np.argsort(abs(K[r<.985,side]))[-24:]]])
            sel=sel[abs(K[sel,side])>.9]
            if not len(sel):continue
            v=V[sel,:,side];phys=np.einsum('ni,nid->nd',v,T[sel])
            A=sc(v[:,0]**2,W0[3,sel])+sc(2*v[:,0]*v[:,1],W0[4,sel])+sc(v[:,1]**2,W0[5,sel])
            coeff=np.linalg.solve(G[sel],(T[sel]@A[:,:,None]))[:,:,0]
            dB=B[1:3,sel].transpose(1,0,2)
            b2=(v[:,0,None]**2*B[3,sel]+2*v[:,0,None]*v[:,1,None]*B[4,sel]+v[:,1,None]**2*B[5,sel])
            delta=(b2-np.einsum('ni,nij->nj',coeff,dB))[:,ids]*n[sel][:,axes]
            delta-=2*K[sel,side,None]*phys[:,axes]*np.einsum('ni,nij->nj',v,dB)[:,ids]
            local=np.zeros((len(sel),nt*size));scale=.45/(1+abs(K[sel,side]))
            local[:,i*size:(i+1)*size]=scale[:,None]*delta
            bend.append(local);br.extend(scale*(K[sel,side]-np.sign(K[sel,side])*.9))
    for i,field in enumerate(fields):
        G=field[1];val=fourier_coordinates(Li@G@Li.swapaxes(1,2)-np.eye(2))
        weights=.22*(1+2*np.linalg.norm(val,axis=1))
        rows=np.concatenate([blocks[j]*((1. if i==j else 0.)-1/nt) for j in range(nt)],axis=2)
        J.append((rows*weights[:,None,None]).reshape(-1,nt*size));res.extend((val*weights[:,None]).ravel())
    if bend:J.extend(bend);res.extend(br)
    J=np.row_stack(J);res=np.asarray(res)
    reg=.045+1e-4*np.linalg.norm(J,axis=0)
    J=np.row_stack([J,np.diag(reg)]);res=np.r_[res,np.zeros(len(reg))]
    dz=lstsq(J,-res,lapack_driver='gelsy')[0].reshape(nt,size)
    ans=np.zeros_like(co)
    for j,(q,a) in enumerate(columns):ans[:,q,a]=dz[:,j]
    return ans/max(1,np.max(abs(ans))/2.0)
def row_score(v):
    return np.log1p(v['gram'])+.65*np.log1p(v['curvature'])-.16*np.log(max(v['min_area'],1e-9))

def cap_stats(ww,other,r):
    rows=[]
    for w,o in zip(ww,other):
        T,G,n,area,II,K,V=fundamental(w)
        d=dict(kmin=float(K.min()),kmax=float(K.max()),min_area_ratio=float((area/r).min()))
        tree=cKDTree(w[0])
        d['cap_self_min_ball']=[float(tree.query(w[0]+sig*n)[0].min()) for sig in (-.991,.991)]
        for name,(X,N) in o.items():
            tr=cKDTree(X)
            d[name]=[float(tr.query(w[0]+sg*n)[0].min()) for sg in (-.991,.991)]+[float(tree.query(X+sg*N)[0].min()) for sg in (-.991,.991)]
        rows.append(d)
    cloud=np.concatenate([ww[0][0],*[v[0] for v in other[0].values()]])
    hull=cloud[ConvexHull(cloud).vertices]
    diam=max(float(cdist(hull[j:j+160],hull).max()) for j in range(0,len(hull),160))
    return rows,diam

def main(cfg,out):
    global S
    tic=time.perf_counter();out.mkdir(exist_ok=True);S=float(cfg['S']);phases=np.array(cfg['phases'])
    caps=[Cap(float(l),1024,52) for l in phases];basis=Modes(10,3)
    r,t=design(13,40,.19);B=basis.jet(r,t);base=[c.jet(r,t) for c in caps]
    rr,tt=design(29,89,.43);bb=basis.jet(rr,tt);ind=[c.jet(rr,tt) for c in caps]
    theta=np.linspace(0,2*np.pi,141,endpoint=False);errors=[]
    for c in caps:
        j=c.jet(np.ones(len(theta)),theta)
        true=c.rim.jet(np.full(len(theta),W),theta)*np.array([1,-S,1,S*S,-S,1])[:,None,None]
        errors.append(float(abs(j-true).max()))
    assert max(errors)<1e-8
    co=np.zeros((len(caps),len(basis.list),3));history=[]
    # Distinct whole caps adjust only their smooth central axial profile, sharing the identical complete rim.
    for shift in cfg['initial_poles']:
        trial=co.copy();trial[:,0,0]=shift
        work=profile(base,B,trial,r,t,caps[0].rim.scale);held=profile(ind,bb,trial,rr,tt,caps[0].rim.scale)
        history.append(dict(kind='seed',shift=shift,work=work,held=held))
    best=min(history,key=lambda a:row_score(a['work'])+row_score(a['held']))
    co[:,0,0]=best['shift'];work=best['work'];held=best['held']
    print('WHOLE_DISK_SEED',json.dumps(best),flush=True)
    for it in range(cfg['steps']):
        direction=optimization_direction(base,B,co,r,basis);accepted=False
        for alpha in (1.,.6,.3,.12,.05,.02):
            test=co+alpha*direction
            a=profile(base,B,test,r,t,caps[0].rim.scale);b=profile(ind,bb,test,rr,tt,caps[0].rim.scale)
            if row_score(a)<row_score(work)-1e-6 and row_score(b)<row_score(held)-1e-6:
                co=test;work=a;held=b;accepted=True
                history.append(dict(kind='real_step',iteration=it,alpha=alpha,work=a,held=b));break
        if not accepted:
            history.append(dict(kind='rejected',iteration=it));break
        print('WHOLE_DISK_UPDATE',json.dumps(history[-1]),flush=True)
    WT,ff,E,Li=full_metrics(ind,bb,co)
    other=[]
    for cap in caps:
        obs=native.disk_obstacles(cap.rim.lam)
        sr,st=np.meshgrid(np.linspace(0,W,9),2*np.pi*np.arange(355)/355,indexing='ij')
        f=cap.rim.jet(sr,st);norm=np.cross(f[1],f[2]);norm/=np.linalg.norm(norm,axis=1)[:,None]
        obs['annulus']=(f[0],norm);other.append(obs)
    geometries,D=cap_stats(WT,other,rr)
    for i,(l,w,f) in enumerate(zip(phases,WT,ff)):
        np.savez_compressed(out/f'complete-polar-disk-{i}.npz',phase=l,r=rr,theta=tt,W=w,G=f[1],N=f[2],II=f[4],K=f[5],relative_eig_minus_one=E[i])
    np.savez_compressed(out/'complete-rim-attached-polar-family.npz',phases=phases,co=co,S=S,W=W,H=H,modes=np.array(basis.list))
    poles=[pole_jet(cap,basis,c) for cap,c in zip(caps,co)]
    pf=[fundamental(z) for z in poles]
    pole_data=[[float(g[3][0]),*g[5][0].tolist()] for g in pf]
    np.savez_compressed(out/'exact-cartesian-pole-jets.npz',W=np.stack(poles),phases=phases)
    result=dict(poles_area_and_principal_values=pole_data,rim_six_jet=errors,family_interpolation='quintic convex coefficient interpolation on the intervals of the real lambda anchors',history=history,final_work=work,final_held=held,
                actual_initial_diameter_lower=D,geometries=geometries,seconds=time.perf_counter()-tic,
                scope='one complete polar disk on the s=W circle of the exact common-metric annulus. Other boundary arcs still require filling.')
    (out/'summary.json').write_text(json.dumps(result)+'\n')
    print('WHOLE_DISK_ACTUAL',json.dumps({k:v for k,v in result.items() if k not in ('history','geometries')}),json.dumps(geometries),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
