"""Joint full-disk physical position fit with a movable initial cap and paired rolling tests."""
import os
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Initial,jet
from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import Receiver
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import global_axis

PI=np.pi
def dot(u,v):return np.einsum('ij,ij->i',u,v)
def norm(u):return np.sqrt(dot(u,u))
def unit(u):return u/np.maximum(norm(u),1.e-12)[:,None]
def smooth(t):
    x=np.clip(t,0.,1.)
    return x**3*(10+x*(-15+6*x))

def fib(n,shift):
    z=1-2*(np.arange(n)+.5)/n
    s=(np.arange(n)*2.399963229728653+shift)%(2*PI)-PI
    return np.column_stack((np.sqrt(1-z*z)*np.cos(s),np.sqrt(1-z*z)*np.sin(s),z))

def angles(P):
    return np.arctan2(P[:,1],P[:,0]),np.arcsin(np.clip(P[:,2],-1.,1.))

def frames(P):
    s,v=angles(P)
    E=np.column_stack((-np.sin(s),np.cos(s),0*s))
    return E,np.cross(P,E)

def gate(P):
    s,v=angles(P)
    c=1.383+.323*np.exp(-(v/.185)**4)
    rel=(np.abs(s/c)**256+np.abs(v/1.009)**256)**(1./256)-1.008
    return smooth(rel/.09)

class Base:
    def __init__(self,a,sigma):
        self.rr=Receiver(a,sigma)
        self.center=np.zeros(3)
    def axis(self,s,v):return global_axis(self.rr,s,v)
    def surface(self,u):return self.rr.surface(u)[:2]

def basis(P,centers,width):
    d=np.sqrt(np.maximum(0,2-2*np.clip(P@centers.T,-1.,1.)))/width
    return gate(P)[:,None]*np.maximum(0,1-d)**4*(1+4*d)

def area_weight(M):return norm(np.cross(M[0],M[1]))

def build(objects,P,C,H,shift):
    A=basis(P,C,H);E,F=frames(P);q=.000005
    B=(basis(unit(P+q*E),C,H)-basis(unit(P-q*E),C,H))/(2*q)
    D=(basis(unit(P+q*F),C,H)-basis(unit(P-q*F),C,H))/(2*q)
    s,v=angles(P)
    jets=[jet(o,s,v) for o in objects]
    ref=jets[0]
    eref=dot(ref[1],ref[1])
    fref=dot(ref[1],ref[2])
    aref=norm(np.cross(ref[1],ref[2]))
    u0norm=np.sqrt(eref);mix=fref/eref;scale=u0norm/aref
    G=(D-mix[:,None]*B)*scale[:,None];B=B/u0norm[:,None]
    plates=[]
    rng=np.random.default_rng(shift)
    for i,(X,U,V,_) in enumerate(jets):
        U,V=U/u0norm[:,None],(V-mix[:,None]*U)*scale[:,None]
        oldn=unit(np.cross(U,V));olda=norm(np.cross(U,V))
        tree=cKDTree(X);_,neighbors=tree.query(X,k=28)
        # Pair each foot with local, intermediate and global physical neighbors.
        idx=np.concatenate([neighbors[:,[1,3,6,12,23]],
                rng.integers(0,len(X),(len(X),10))],axis=1)
        I=np.repeat(np.arange(len(X)),idx.shape[1]);J=idx.ravel()
        d=norm(X[J]-X[I]);keep=(d>.025)&(d<1.15)
        I=I[keep];J=J[keep];den=np.maximum(d[keep]**2,.002)
        plates.append((X,U,V,oldn,olda,I,J,den))
    return A,B,G,plates,aref/np.sum(aref),4*PI*np.mean(aref)

class Problem:
    def __init__(self,objects,P,C,H,shift):
        self.A,self.B,self.D,self.parts,self.w,self.refarea=build(objects,P,C,H,shift)
        self.n=len(C);self.k=len(objects)
    def solve(self,vec,barrier,diagnose=False):
        coef=vec.reshape(self.k,self.n,3)
        m=[]
        for p,A0 in enumerate(self.parts):
            X0,U0,V0,n0,a0,I,J,den=A0
            X=X0+self.A@coef[p];U=U0+self.B@coef[p];V=V0+self.D@coef[p]
            cross=np.cross(U,V);ar=np.maximum(norm(cross),1.e-10);N=cross/ar[:,None]
            m.append(dict(X=X,U=U,V=V,ar=ar,N=N,cross=cross,E=dot(U,U),F=dot(U,V),G=dot(V,V)))
        keys=('E','F','G');mean={k:np.mean([q[k] for q in m],axis=0) for k in keys}
        loss=0.; grad=[];report=[]
        for p,(q,part) in enumerate(zip(m,self.parts)):
            X0,U0,V0,n0,a0,I,J,den=part;X,U,V,N,ar=[q[k] for k in ('X','U','V','N','ar')]
            ex,fx,gx=(q[k]-mean[k] for k in keys)
            sq=ex**2+2*fx**2+gx**2
            # logcosh-like pseudo-Huber prevents a concentrated raw polar
            # chart defect from controlling all steps.
            hscale=.33
            root=np.sqrt(1.+sq/hscale**2)
            loss+=np.sum(2*self.w*sq/(root+1))
            # The multi-pose mean depends on every pose. Remove its derivative
            # after constructing the covectors for all poses below.
            w=self.w/root
            GU=np.zeros_like(U);GV=np.zeros_like(V);GX=np.zeros_like(X)
            Z=X[J]-X[I];n=dot(N[I],Z);dd=dot(Z,Z)
            residual=(2*.201*np.abs(n)-dd)/den
            active=np.maximum(0.,residual)
            wt=barrier/len(I)
            loss+=wt*np.sum(active**2)
            v=2*wt*active/den
            dZ=v[:,None]*(2*.201*np.sign(n)[:,None]*N[I]-2*Z)
            np.add.at(GX,J,dZ);np.add.at(GX,I,-dZ)
            gn=np.zeros_like(N)
            np.add.at(gn,I,(v*2*.201*np.sign(n))[:,None]*Z)
            gc=(gn-dot(gn,N)[:,None]*N)/ar[:,None]
            sign=dot(q['cross'],n0)/a0
            av=np.minimum(0.,sign-.30)
            loss+=8*np.mean(av**2)
            gc+=(16*av/(len(av)*a0))[:,None]*n0
            GU+=np.cross(V,gc);GV+=np.cross(gc,U)
            if p==0:
                rr=norm(X);d=np.maximum(0,rr-1.035)
                loss+=70*np.mean(d**2)
                GX+=(140*d/(len(X)*np.maximum(rr,1.e-10)))[:,None]*X
            cc=coef[p];loss+=2.e-4*np.sum(cc*cc)
            grad.append([GX,GU,GV,np.column_stack((w*ex,2*w*fx,w*gx))])
            if diagnose:
                uk=2*np.abs(n)/dd
                ref=m[0];er=ref['E'];fr=ref['F'];de=er*ref['G']-fr*fr
                e1=q['E']/er-1
                e2=(q['F']-q['E']*fr/er)/np.sqrt(de)
                e3=(q['G']-2*q['F']*fr/er+q['E']*(fr/er)**2)*er/de-1
                peak=(np.abs(e1+e3)+np.hypot(e1-e3,2*e2))/2
                report.append(dict(relative_q=np.quantile(peak,[.5,.9,.99,1.]).tolist(),
                    rms=float(np.sqrt(np.sum(self.w*(e1**2+2*e2**2+e3**2)))),
                    max_pair_curvature=float(uk.max()),q99_pair=float(np.quantile(uk,.99)),
                    min_oriented=float(sign.min()),sample_area=float(self.refarea*np.sum(self.w*ar)),
                    max_world_radius=float(norm(X).max()),max_displacement=float(norm(X-X0).max())))
        avg=np.mean([g[3] for g in grad],axis=0)
        rates=[]
        for p,(GX,GU,GV,M) in enumerate(grad):
            z=M-avg;U=m[p]['U'];V=m[p]['V']
            GU+=4*z[:,0,None]*U+2*z[:,1,None]*V
            GV+=2*z[:,1,None]*U+4*z[:,2,None]*V
            rates.append(self.A.T@GX+self.B.T@GU+self.D.T@GV+.0004*coef[p])
        if diagnose:return dict(objective=float(loss),poses=report)
        return loss,np.asarray(rates).ravel()

def main():
    nc=int(os.environ['CENTERS']);train=fib(2550,.729);test=fib(6990,.2142)
    raw=fib(nc*2,.7);cc=raw[gate(raw)>.005]
    width=2.95/np.sqrt(nc/25)
    width=min(.98,max(.56,width))
    objs=[Initial(1500),Base(.83,.9294921875),Base(.66,.9091796875)]
    fit=Problem(objs,train,cc,width,5512)
    check=Problem(objs,test,cc,width,6796)
    x=np.zeros(9*len(cc));out=[]
    np.seterr(over='raise',invalid='raise')
    for stage,b in enumerate([0,1.2,12.]):
        if stage:
            z=minimize(lambda y:fit.solve(y,b),x,jac=True,method='L-BFGS-B',
                bounds=[(-.55,.55)]*len(x),options=dict(maxiter=180,ftol=1.e-11,gtol=3e-7,maxls=24))
            x=z.x
        rec=dict(stage=stage,barrier=b,centers=len(cc),width=width,
                 train=fit.solve(x,b,True),test=check.solve(x,b,True))
        print('JOINT_TRUE_WHOLE_DISKS',json.dumps(rec),flush=True)
        out.append(rec)
    np.savez_compressed('joint-control.npz',coef=x,centers=cc,width=width)
    Path('joint-full-disks.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
