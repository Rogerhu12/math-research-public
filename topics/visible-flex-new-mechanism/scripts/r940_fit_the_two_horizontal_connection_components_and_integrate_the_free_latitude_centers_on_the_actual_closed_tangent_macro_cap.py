"""Change one closed cap by the metric connection of its projected disk and by integrated latitude translations."""
import json
import sys
from math import comb
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog,brentq
from r940_close_every_material_latitude_after_rotating_its_true_horizontal_tangent_and_changing_its_physical_height_on_the_new_waist_movie import Disk,Initial,FromInitialWaist,TAU,R,raw,normalized,rates

ETA=.982
MODES=[(0,False)]+[(k,s) for k in (2,4,6,8) for s in (False,True)]
RADIAL=[64*comb(3,j)*Polynomial([0,1])**(3+j)*Polynomial([1,-1])**(6-j) for j in range(4)]
N=4*len(MODES);NC=12;DIM=2*(N+NC)
def clock(t):return np.array([t,4*t*(1-t)])
def cplx(X):return X[...,0]+1j*X[...,1]
def dot(X,Y):return (X*Y).sum(axis=-1)

class Moving(Disk):
    def __init__(self,W,rim,y,n):
        super().__init__(W,rim,y,n);self.set=np.zeros(DIM);self.rf=[]
        r=np.minimum(self.Y/ETA,1);on=(self.Y<ETA)
        a,b,c,d=[[] for _ in range(4)]
        for b0 in RADIAL:
            v=b0(r)*on;vy=b0.deriv()(r)/ETA*on;vyy=b0.deriv(2)(r)/ETA**2*on
            self.rf.append((ETA*(b0.integ()(r)-b0.integ()(0.)),v,vy))
            for k,is_sin in MODES:
                trig=np.sin(k*self.U) if is_sin else np.cos(k*self.U)
                trig_u=k*np.cos(k*self.U) if is_sin else -k*np.sin(k*self.U)
                a.append(v*trig);b.append(vy*trig);c.append(vyy*trig);d.append(v*trig_u)
        self.B=[np.stack(arr,axis=-1) for arr in (a,b,c,d)]
        self.ctr=[np.stack([v[k] for v in self.rf],axis=-1) for k in (0,1,2)]
    def values(self,t):return clock(t)@self.set.reshape(2,-1)
    def turn_field(self,t,Y,U):
        v=self.values(t)[:N]
        return [B@v for B in self.B]
    def physical(self,t,p):
        X,st=super().physical(t,p)
        if t==0:return X,st
        v=self.values(t)[N:].reshape(4,3)
        d=np.zeros_like(self.base)
        for j,B in zip((0,1,3),self.ctr):d[:,:,j]=B@v
        return X+normalized(self.w,d.reshape(-1,6,3)),st
    def connection(self,t,p):
        X,st=self.physical(t,p);X=raw(self.w,X).reshape(self.base.shape)
        I=self.base;zy,zu,zyu,zuu=[X[:,:,j,2] for j in (1,2,4,5)]
        U=cplx(X[:,:,2]);Y=cplx(X[:,:,1]);Yu=cplx(X[:,:,4]);Uu=cplx(X[:,:,5])
        E=dot(I[:,:,1],I[:,:,1])-zy**2;F=dot(I[:,:,1],I[:,:,2])-zy*zu;G=dot(I[:,:,2],I[:,:,2])-zu**2
        ell=np.sqrt(np.maximum(G,1e-25));A=F/ell;Bs=E-A*A
        Eu=2*(dot(I[:,:,1],I[:,:,4])-zy*zyu);Gu=2*(dot(I[:,:,2],I[:,:,5])-zu*zuu)
        Gy=2*(dot(I[:,:,2],I[:,:,4])-zu*zyu)
        Fu=dot(I[:,:,4],I[:,:,2])+dot(I[:,:,1],I[:,:,5])-zyu*zu-zy*zuu
        Au=Fu/ell-F*Gu/(2*ell**3)
        orientation=np.sign(np.imag(np.conj(cplx(I[:,:,2]))*cplx(I[:,:,1])))
        B=np.where(orientation>=0,1.,-1.)*np.sqrt(np.maximum(Bs,1e-17))
        ok=(Bs>.006*np.maximum(E,1e-8))&(E>0)&(self.Y>.018)&(self.Y<.975)&(abs(U)>1e-6)
        Bu=(Eu-2*A*Au)/(2*B);wu=(Au-Gy/(2*ell))/B;wy=(Bu+A*wu)/ell
        actual_y=(Yu/U).imag;actual_u=(Uu/U).imag
        err_u=actual_u-wu;err_y=actual_y-wy
        norm2=dot(I[:,:,1],I[:,:,1])-dot(I[:,:,1],I[:,:,2])**2/dot(I[:,:,2],I[:,:,2])
        scale=np.maximum(np.sqrt(np.maximum(norm2,0.)),1e-4)
        ideal=(A+1j*B)*U/abs(U)-Y
        # Project the turning columns through both actual real closure constraints and their y derivative.
        v,vy,_,vu=self.B;h=self.hh
        J=np.mean(1j*U[:,:,None]*h[None,:,:],axis=1)
        Mat=np.stack((J.real,J.imag),axis=1)
        def solve(z):return -np.linalg.solve(Mat,np.stack((z.real,z.imag),axis=1))
        b=solve(np.mean(1j*U[:,:,None]*v,axis=1))
        fix=np.einsum('ui,yij->yuj',h,b);effective=v+fix
        du=vu+np.einsum('ui,yij->yuj',np.c_[-h[:,1],h[:,0]],b)
        by=solve(np.mean(1j*(Yu[:,:,None]*effective+U[:,:,None]*vy),axis=1))
        dy=vy+np.einsum('ui,yij->yuj',h,by)
        weight=np.sqrt(np.minimum(1.,Bs/np.maximum(E,.0001)).clip(0.,1.))/scale
        L=np.vstack(((weight[:,:,None]*B[:,:,None]*du)[ok],(weight[:,:,None]*(ell[:,:,None]*dy-A[:,:,None]*du))[ok]))
        target=-np.r_[(weight*B*err_u)[ok],(weight*(ell*err_y-A*err_u))[ok]]
        # Use the full space tangent to recover the common translation velocity on regular latitudes.
        # The geodesic curvature is determined by the actual reference metric, including its mixed entry.
        g22=dot(I[:,:,2],I[:,:,2]);ell0=np.sqrt(g22);mixed=dot(I[:,:,1],I[:,:,2])/g22
        b0=scale;a0=mixed*ell0
        T=X[:,:,2]/ell0[:,:,None];Tu=(X[:,:,5]-T*dot(T,X[:,:,5])[:,:,None])/ell0[:,:,None]
        k2=dot(Tu,Tu);k=np.sqrt(np.maximum(k2,1e-30));normal=Tu/k[:,:,None]
        c=dot(I[:,:,1]-mixed[:,:,None]*I[:,:,2],I[:,:,5])/(ell0*b0)
        valid=(k>abs(c)+2e-6)&(self.Y>.014)&(self.Y<.978)
        comp=np.clip(c/k,-1.,1.);binormal=np.cross(T,normal)
        common=(a0[:,:,None]*T+b0[:,:,None]*comp[:,:,None]*normal-X[:,:,1])
        spin=b0[:,:,None]*np.sqrt(np.maximum(0.,1.-comp**2))[:,:,None]*binormal
        nr=valid.sum(axis=1);vrows=nr>.82*self.U.shape[1]
        def side(x):
            m=np.sum(np.where(valid[:,:,None],x,0.),axis=1)/np.maximum(1,nr)[:,None]
            residual=dot(x-m[:,None,:],x-m[:,None,:])
            err=np.sum(np.where(valid,residual,0.),axis=1)/np.maximum(1,nr)+.03*dot(m,m)
            return err,m
        ep,cp=side(common+spin);em,cm=side(common-spin)
        cc3=np.where((ep<em)[:,None],cp,cm)
        # With fixed height a turn changes |T_u|^2 by 2(1-beta^2) theta_u delta(theta_u).
        # Exact g and two-sided curvature require c^2 <= |T_u|^2 <= c^2+(ell0/R)^2.
        desired=np.clip(k2,c*c,c*c+(ell0/R)**2)-k2
        act=abs(desired)>.0002
        if act.any():
            coeff=2*(1-(zu/ell0)**2)*actual_u
            norm=1/np.maximum(1.,c*c+(ell0/R)**2)
            L=np.vstack((L,(norm[:,:,None]*coeff[:,:,None]*du)[act]));target=np.r_[target,(norm*desired)[act]]
        frac=np.sum(ok,axis=1);rid=frac>.70*self.U.shape[1]
        cent=np.sum(np.where(ok,ideal,0.),axis=1)/np.maximum(1,frac)
        # Smooth translation velocity is integrated from the exact marked waist; the pole is free to move.
        CB=self.ctr[1][:,0,:][rid]
        # An additional vertical translation velocity does not change either angular tangent.
        # On a rank-two projected ring, solve for a single height slope using the full winding constraint.
        gyu=dot(I[:,:,1],I[:,:,2]);guu=dot(I[:,:,2],I[:,:,2]);d0=gyu*zu/guu
        n1=zu*(dot(I[:,:,2],I[:,:,5])-zu*zuu)/G-zuu
        n0=dot(I[:,:,1],I[:,:,5])-gyu*(dot(I[:,:,2],I[:,:,5])-zu*zuu)/G
        cap=np.sqrt(np.maximum(norm2*G/guu,0.))
        shift=np.zeros(len(self.y));vertical=np.zeros(len(self.y),bool);witness=[]
        for i in range(len(self.y)):
            if not .018<self.y[i]<.975 or min(G[i])<=0:continue
            lo=max(-1.0,float(np.max(d0[i]-cap[i]-zy[i])));hi=min(1.0,float(np.min(d0[i]+cap[i]-zy[i])))
            if hi-lo<=1e-5:continue
            lo+=2.e-5*(hi-lo);hi-=2.e-5*(hi-lo)
            sg=np.sign(np.median(orientation[i]))
            if sg==0 or not np.all(orientation[i]==sg):continue
            winding=int(round(np.angle(np.roll(U[i],-1)/U[i]).sum()/TAU))
            def gap(k):
                z=zy[i]+k
                den=norm2[i]*G[i]-guu[i]*(z-d0[i])**2
                if min(den)<=0:raise ValueError('outside regular projection window')
                return float(np.mean((n0[i]+n1[i]*z)/(sg*np.sqrt(den)))-winding)
            stations=np.unique(np.r_[np.linspace(lo,hi,29),np.clip(0.,lo,hi)])
            val=[gap(v) for v in stations]
            roots=[stations[j] for j in range(len(val)) if abs(val[j])<1e-12]
            for j in range(len(val)-1):
                if val[j]*val[j+1]<0:roots.append(brentq(gap,stations[j],stations[j+1],xtol=2e-13))
            k=min(roots,key=abs) if roots else stations[np.argmin(abs(np.asarray(val))+.015*abs(stations))]
            shift[i]=k;vertical[i]=True;witness.append([float(self.y[i]),float(k),len(roots),gap(k)])
        VB=self.ctr[1][:,0,:][vertical]
        return L,target,CB,cent[rid],VB,shift[vertical],self.ctr[1][:,0,:][vrows],cc3[vrows],dict(
                whole_regular_space_rings=int(np.sum(valid.all(axis=1))),masked_space_rings=int(vrows.sum()),
                largest_space_curvature_deficit=float(np.max(c*c-k2)),largest_space_curvature_excess=float(np.max(k2-c*c-(ell0/R)**2)),
                vertical_winding=witness,rows=int(ok.sum()),total=ok.size,radial_centers=int(rid.sum()),
                required_turn_min=float(np.min(np.mean(wu[ok.all(axis=1)],axis=1),initial=1)),
                required_turn_max=float(np.max(np.mean(wu[ok.all(axis=1)],axis=1),initial=1)),
                rms=float(np.sqrt(np.mean(target**2))))
def fit(A,b,ridge):
    A=np.vstack(A);b=np.concatenate(b);d=np.maximum(np.linalg.norm(A,axis=0),1e-9)
    Z=A/d;xx=np.linalg.lstsq(np.vstack((Z,ridge*np.eye(len(d)))),np.r_[b,np.zeros(len(d))],rcond=1e-9)[0]
    return xx/d
def directions(B,p,times):
    A=[];b=[];C=[];d=[];V=[];slopes=[];F=[];f=[];logs=[]
    for t in times:
        l,x,cb,cc,vb,slope,cf,cv,diag=B.connection(t,p);logs.append(diag)
        A.append(np.hstack([v*l for v in clock(t)]));b.append(x)
        C.append(np.hstack([v*cb for v in clock(t)]));d.append(cc)
        V.append(np.hstack([v*vb for v in clock(t)]));slopes.append(slope)
        F.append(np.hstack([v*cf for v in clock(t)]));f.append(cv)
    turn=fit(A,b,.045).reshape(2,N)
    center=np.stack((fit(C,[q.real for q in d],.05),fit(C,[q.imag for q in d],.05),fit(V,slopes,.055)),axis=-1).reshape(2,NC)
    raw=[];MM=np.tile([m for m,is_sin in MODES],4)
    for mask in (MM==0,MM==2,MM==4,MM>=6):
        x=np.zeros((2,N+NC));x[:,:N][:,mask]=turn[:,mask];raw.append(x)
    for mode in range(2):
        for axis in range(3):
            x=np.zeros((2,N+NC));x[mode,N+axis::3]=center[mode,axis::3];raw.append(x)
    space=np.stack([fit(F,[c[:,j] for c in f],.055) for j in range(3)],axis=-1).reshape(2,NC)
    for axis in range(3):
        x=np.zeros((2,N+NC));x[:,N+axis::3]=space[:,axis::3];raw.append(x)
    # Direct smooth spatial translation on both sides of the worst radial station survives a nearly zero mean load.
    for axis in range(3):
        x=np.zeros((2,N+NC));x[0,N+axis::3]=(.07,.12,-.12,-.07);raw.append(x)
    D=[]
    for xx in raw:
        mag=np.max(abs(xx))
        if mag>1e-8:D.append((xx/max(1.,mag/.45)).ravel())
    return np.stack(D),logs
def direction_lp(B,p,ts,cols):
    mats=[];rhs=[];origin=B.set.copy()
    for t in ts:
        B.set=origin;_,g,k=B.prices(t,p,False)
        gi=np.argsort(g)[-35:];ki=np.argsort(k)[-38:];val=np.r_[g[gi],k[ki]];J=[]
        for col in cols:
            h=2e-4;B.set=origin+h*col;_,g1,k1=B.prices(t,p,False)
            B.set=origin-h*col;_,g2,k2=B.prices(t,p,False)
            J.append(np.r_[g1[gi]-g2[gi],k1[ki]-k2[ki]]/(2*h))
        A=np.zeros((len(val),len(cols)+2));A[:,:len(cols)]=np.stack(J,axis=1);A[:len(gi),-2]=-1;A[len(gi):,-1]=-1
        mats.append(A);rhs.append(-val)
    B.set=origin
    lp=linprog(np.r_[np.zeros(len(cols)),1.,3.],A_ub=np.vstack(mats),b_ub=np.concatenate(rhs),bounds=[(-1.,1.)]*len(cols)+[(0,None),(.985,None)],method='highs')
    return lp.x[:-2]@cols if lp.success else None
def assess(B,p,ts,x,feet):
    B.set=x;rows=[B.prices(float(t),p,feet)[0] for t in ts]
    score=rates(rows)
    if feet:score+=2*max(0.,max(r['ordinary'] for r in rows)-1,1-min(r['opposite'] for r in rows))
    return score,rows
def main(root,aux,out):
    old,=aux.rglob('closed-physical-angular-tangents-and-free-height-on-the-actual-changed-macro-waist.json')
    old=json.loads(old.read_text());p=np.array(old['actual_parameters']);W=Initial(root)
    f,=aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json');params=json.loads(f.read_text())['selected']['params']
    if old['input']!=params:raise ValueError('wrong true waist')
    rim=FromInitialWaist(W,params);a=rim.terminal.weights>0;rim.terminal.angles=rim.terminal.angles[a];rim.terminal.weights=rim.terminal.weights[a]
    ts=(.25,.5,.75,1.);held=np.linspace(0,1,17);x=np.zeros(DIM);hot=[]
    out.mkdir(exist_ok=True);name=out/'two-component-metric-connection-and-integrated-center-on-the-selected-actual-closed-tangent-world.json'
    info=dict(parent=p.tolist(),true_turn_basis=len(x),steps=[],trials=[])
    def save():name.write_text(json.dumps(info))
    def bank(n,m,shift,yhot):
        y=np.unique(np.r_[0.,.012,.055,.89,.965,.982,.9999998,(np.arange(n)+shift)/n,yhot])
        return Moving(W,rim,y,m)
    H=bank(35,193,.633,hot);B=bank(20,97,.387,hot)
    # Compare one new complete correction against independently differentiated returned positions.
    probe=np.zeros(DIM);probe[1]=.047;probe[N]=.035;probe[N+2]=-.019;probe[N+NC+3]=.031
    check={}
    for nn in (97,257):
        hh=6e-5;yy=.518322
        chk=Moving(W,rim,np.array([yy-hh,yy-hh/2,yy,yy+hh/2,yy+hh]),nn);chk.set=probe
        P=raw(chk.w,chk.physical(.72,p)[0]).reshape(5,nn,6,3)
        errors=[]
        for dh,i,j in ((hh,0,4),(hh/2,1,3)):
            aa=(P[j,:,0]-P[i,:,0])/(2*dh);bb=(P[j,:,0]+P[i,:,0]-2*P[2,:,0])/dh**2
            errors.append([float(np.max(abs(aa-P[2,:,1])/(1+abs(aa)))),float(np.max(abs(bb-P[2,:,3])/(1+abs(bb))))])
        check[str(nn)]=errors
    info['actual_position_jet_FD']=check;save()
    print('INDEPENDENT DERIVATIVES OF THE FULL TURN AND TRANSLATION POSITION',check,flush=True)
    score,base=assess(H,p,held,x,True);info['independent_loaded_parent']=base;info['actual_controls']=x.tolist();save()
    print('RESTORED REAL CLOSED TANGENT CAP AND ITS TWO CONNECTION COMPONENTS',p.tolist(),score,base[-1],flush=True)
    for it in range(8):
        B.set=x;cols,diag=directions(B,p,ts)
        d=direction_lp(B,p,ts,cols)
        if d is None:break
        trial=[d,cols.sum(axis=0)];rank=[]
        for j,dx in enumerate(trial):
            for f in (1.,.5,.25,.10):
                z=x+f*dx
                try:cost,_=assess(B,p,ts,z,False)
                except (ValueError,np.linalg.LinAlgError):continue
                rank.append((cost,j,f,z))
        yes=False
        for _,j,f,z in sorted(rank,key=lambda w:w[0])[:4]:
            try:cost,rows=assess(H,p,held,z,True)
            except (ValueError,np.linalg.LinAlgError):continue
            info['trials'].append(dict(it=it,j=j,f=f,cost=cost,at=rows[-1]));save()
            for rr in sorted(rows,key=lambda w:max(w['focal'],w['gram']),reverse=True)[:4]:
                hot.extend([rr['focal_hot'][0],rr['gram_hot'][0]])
            if cost>=score-1e-7:continue
            x=z;score=cost;info['steps'].append(dict(it=it,j=j,f=f,rows=rows,connection=diag,controls=x.tolist()));info['actual_controls']=x.tolist();save()
            print('RETAINED ACTUAL FULL METRIC CONNECTION AND FREE HORIZONTAL CENTER STEP',it,score,rows[-1],flush=True);yes=True;break
        if not yes:break
        B=bank(20,97,.387,np.unique(hot))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
