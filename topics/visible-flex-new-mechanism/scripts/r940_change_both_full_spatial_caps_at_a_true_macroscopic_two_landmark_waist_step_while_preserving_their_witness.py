"""Nonlinear complete two-cap changes at fixed space waist with optional preservation of the actual two-foot vector."""
from pathlib import Path
import sys,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial.distance import cdist
from r940_solve_the_complete_two_cap_linearized_three_Gram_problem_with_nonplanar_material_waist_loads_on_the_actual_fifth_sphere import World,Bank
from r940_evaluate_both_complete_finite_caps_clamped_to_the_nonplanar_rectifying_waist_of_the_fifth_sphere import one,prepare,fields,spec

def vec(x):return np.asarray(x).tolist()
def norm(a):return np.sqrt(np.einsum('...i,...i->...',a,a))
class Fit:
    def __init__(self,world,old,load,coef,y,th,t,nspace,nmode):
        self.w=world;self.y=y;self.th=th;self.t=t;self.bank=Bank(world,nspace,nmode)
        # Extract the complete finite tangent pair from the same explicitly integrated rim, before adding this new physical increment.
        self.prep=prepare(world,old,coef,y,th)
        from r940_evaluate_both_complete_finite_caps_clamped_to_the_nonplanar_rectifying_waist_of_the_fifth_sphere import seam
        from r940_evaluate_both_complete_finite_caps_clamped_to_the_nonplanar_rectifying_waist_of_the_fifth_sphere import col
        p,q,r,d,x,vf,vy,vt=self.prep
        self.r=r;self.d=d;self.x=x
        self.P=[];self.Q=[];self.X=[]
        for eps in (t,-t):
            Bs,Cs,st=seam(world,th,eps,load,2048)
            a,b,c=Bs;da,db,dc=Cs;yy=y[:,None,None];chi=(1-yy**3)**3
            f=a+yy*b+.5*yy**2*c;cy=-9*yy**2*(1-yy**3)**2
            self.P.append(p+eps*vy+col(col(r/(2*np.sqrt(d))))*(cy*f+chi*(b+yy*c)))
            self.Q.append(q+eps*vt+col(col(np.divide(chi[:,0,0],r,out=np.zeros_like(r),where=r>0)))*(da+yy*db+.5*yy**2*dc))
            self.X.append(x+eps*vf+chi*f)
        bank=self.bank
        rad=bank.rad(y)[:,3:];dy=bank.rad(y,1)[:,3:];self.radv=rad
        wave=np.exp(1j*np.outer(th,bank.mode))*np.where(bank.cs,-1j,1);self.cosine=wave.real
        self.sections=[]
        for i,v in enumerate(y):
            ids=np.flatnonzero((rad[i]!=0)|(dy[i]!=0));m=bank.mode;k=bank.q
            rp=r[i]**np.maximum(0,k-1)
            fy=(-2*v**3*k*rp*rad[i,ids,None]+r[i]**(k+1)*dy[i,ids,None])/(2*np.sqrt(d[i]))
            ft=rad[i,ids,None]*rp*np.where(m==0,0,1)
            X=(wave.real[:,None,:]*fy).reshape(len(th),-1)
            Y=((1j*m*wave).real[:,None,:]*ft).reshape(len(th),-1)
            cols=(ids[:,None]*len(m)+np.arange(len(m))).ravel()
            self.sections.append((cols,X,Y,np.tile(bank.ax,len(ids))))
    def values(self,c,side):
        pos,py,pt=fields(self.bank,c,self.y,self.th,self.r,self.d)
        return self.X[side]+pos,self.P[side]+py,self.Q[side]+pt
    def choose(self):
        n,m=self.x.shape[:2];ids=np.unique(np.linspace(0,n-1,19).astype(int));js=np.unique(np.linspace(0,m-1,45).astype(int))
        points=np.array([(sg,i,j) for sg in (0,1) for i in ids for j in js]);a=[];b=[]
        for sg,i,j in points:
            ref=[1,1,1-2*sg];a.append(self.x[i,j]*ref);b.append(self.X[sg][i,j]*ref)
        A=cdist(a,a);B=cdist(b,b);loc=np.unravel_index(np.argmax(abs(B-A)),B.shape)
        p0,p1=points[list(loc)];self.mark=[p0,p1];self.refdist=float(A[loc]);self.target=float(B[loc]);C=[]
        for side in (0,1):
            Z=np.zeros((3,self.bank.nc))
            for sign,(sg,i,j) in zip((1,-1),self.mark):
                if sg!=side:continue
                raw=self.radv[i,:,None]*self.r[i]**self.bank.q*self.cosine[j]
                for ax in range(3):
                    z=sign*raw*(self.bank.ax==ax)*(1-2*(ax==2 and sg==1));Z[ax]+=z.ravel()
            C.append(Z)
        self.C=C
        return dict(landmarks=[[int(sg),float(self.y[i]),float(self.th[j])] for sg,i,j in self.mark],base=self.refdist,original_endpoint=self.target,two_point_lower=abs(self.target-self.refdist)/2)
    def evaluate(self,cs):
        areas=[];mac=[];frob=0;peak=0;sort=[];P=[];Q=[];positions=[]
        for side,c in enumerate(cs):
            x,p,q=self.values(c,side);z,g=spec(p,q);frob+=np.mean(g[...,0]**2+2*g[...,1]**2+g[...,2]**2)/2;peak=max(peak,float(z.max()));areas.append(float(np.min(norm(np.cross(p,q)))))
            sort.append(float(np.percentile(z,99)));P.append(p);Q.append(q);positions.append(x)
        report=dict(rms=float(np.sqrt(frob)),peak=peak,percentile99=sort,minimum_normalized_area=areas)
        if hasattr(self,'mark'):
            for sg,i,j in self.mark:mac.append(positions[sg][i,j]*[1,1,1-2*sg])
            report['material_pair_lower']=float(abs(norm(mac[0]-mac[1])-self.refdist)/2)
        return report,P,Q
    def matrix(self,p,q):
        bank=self.bank;D=sparse.lil_matrix((bank.nc,bank.nc));h=np.zeros(bank.nc)
        for i,(c,X,Y,ax) in enumerate(self.sections):
            if not len(c):continue
            ph=p[i][:,ax];qh=q[i][:,ax]
            V=np.stack((2*X*ph,np.sqrt(2)*(X*qh+Y*ph),2*Y*qh),axis=1)
            _,g=spec(p[i],q[i]);g[:,1]*=np.sqrt(2)
            # A fixed nonzero floor retains every material station.
            w=np.sqrt(1+np.minimum(6,np.linalg.norm(g,axis=1)))
            V=(V*w[:,None,None]).reshape(-1,len(c));e=(g*w[:,None]).ravel()
            D[np.ix_(c,c)]+=V.T@V;h[c]-=V.T@e
        return D.tocsc(),h
    def direction(self,cs,anchor,damp,P,Q):
        rhs=[];R=[]
        for side in (0,1):
            H,h=self.matrix(P[side],Q[side]);sc=1/np.sqrt(np.maximum(1e-15,H.diagonal()))
            D=sparse.diags(sc);L=splu((D@H@D+damp*sparse.eye(len(sc))).tocsc())
            h0=L.solve(sc*h)*sc
            jac=self.C[side] if anchor else np.zeros((3,len(sc)))
            Z=L.solve(sc[:,None]*jac.T)*sc[:,None]
            R.append(Z);rhs.append(h0)
        if anchor:
            M=sum(self.C[i]@R[i] for i in (0,1));d=sum(self.C[i]@rhs[i] for i in (0,1))
            lam=np.linalg.pinv(M,rcond=1e-13)@d
            rhs=[v-b@lam for v,b in zip(rhs,R)]
        return rhs
def curvature(world,old,load,coef,bank,cs,t):
    # A separate non-certified derivative audit at interior sites; the original all-domain tube is not inherited here.
    yy=np.r_[np.linspace(.000013,.87,49),np.linspace(.874,.993,30),1-10.**(-np.linspace(2.2,6,13))]
    th=(np.arange(173)+.168)*2*np.pi/173;v=np.minimum(np.minimum(yy,1-yy)*.1,2e-6)
    central=Fit(world,old,load,coef,yy,th,t,bank.ns,bank.mm);a=Fit(world,old,load,coef,yy-v,th,t,bank.ns,bank.mm);b=Fit(world,old,load,coef,yy+v,th,t,bank.ns,bank.mm)
    fre=np.fft.fftfreq(len(th),1/len(th));out=[]
    for i in (0,1):
        X,P,Q=central.values(cs[i],i);N=np.cross(P,Q);N/=norm(N)[...,None]
        Pa=a.values(cs[i],i)[1];Pb=b.values(cs[i],i)[1];Ry=central.r/(2*np.sqrt(central.d))
        d1=(Pb-Pa)*((Ry/(2*v))[:,None,None])
        def angular(z):return np.fft.ifft((1j*fre)[None,:,None]*np.fft.fft(z,axis=1),axis=1).real/central.r[:,None,None]
        def dp(z):return np.einsum('...i,...i->...',N,z)
        E=np.stack((P,Q),axis=-2);G=E@np.swapaxes(E,-1,-2);B=np.empty_like(G)
        B[...,0,0]=dp(d1);B[...,0,1]=B[...,1,0]=dp(angular(P));B[...,1,1]=dp(angular(Q));L=np.linalg.inv(np.linalg.cholesky(G))
        ks=np.max(abs(np.linalg.eigvalsh(L@B@np.swapaxes(L,-1,-2))),axis=-1);k=np.unravel_index(np.argmax(ks),ks.shape)
        out.append([float(ks[k]),float(yy[k[0]]),float(th[k[1]])])
    return out
def run(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');response,=root.rglob('waist-response-41-19.npz')
    w=World(world);h=np.load(response);old=Bank(w,41,19);load=h['load'];coef=h['coefficients']@load;summary=[]
    for t,anchor in ((.1,True),(.1,False),(.02,True)):
        ns,mm=23,13;y=np.r_[0.,(np.arange(83)+.378)/83,1.,1-1e-7];th=(np.arange(107)+.213)*2*np.pi/107
        f=Fit(w,old,load,coef,y,th,t,ns,mm);marks=f.choose();cs=[np.zeros(f.bank.nc),np.zeros(f.bank.nc)]
        yh=np.r_[0.,(np.arange(177)+.461)/177,1-1e-8,1.];uh=(np.arange(191)+.781)*2*np.pi/191
        g=Fit(w,old,load,coef,yh,uh,t,ns,mm);hist=[];damp=2e-5
        for step in range(12):
            cur,P,Q=f.evaluate(cs);delta=f.direction(cs,anchor,damp,P,Q);trial=[];passed=False
            for j in range(9):
                alpha=2.**-j;v=[x+alpha*d for x,d in zip(cs,delta)];ret=f.evaluate(v)[0]
                trial.append([alpha,ret['rms'],ret['peak']])
                if ret['rms']<cur['rms']*(1-1e-8) and ret['peak']<=cur['peak']*1.03 and (not anchor or ret['material_pair_lower']>=marks['two_point_lower']-1e-8):
                    cs=v;passed=True;damp=max(damp/2,1e-8);break
            hist.append(dict(current=cur,accepted=passed,trials=trial))
            if not passed:damp*=15
            if damp>1:break
        final=f.evaluate(cs)[0];held=g.evaluate(cs)[0];kap=curvature(w,old,load,coef,f.bank,cs,t)
        labels=dict(t=t,anchor=anchor,world='6294025b',spans=ns,angular_order=mm,marks=marks,accepted=sum(x['accepted'] for x in hist),initial=hist[0]['current'],final_training=final,independent=held,interior_focal=kap)
        tag='actual-full-nonlinear-caps-'+str(t)+'-'+str(int(anchor));np.savez_compressed(out/(tag+'.npz'),upper=cs[0],lower=cs[1],h=load,t=t,spans=ns,angular_order=mm,mark=f.mark)
        (out/(tag+'.json')).write_text(json.dumps(dict(summary=labels,history=hist),separators=(',',':'),allow_nan=False))
        summary.append(labels);print('NONLINEAR COMPLETE CAPS',json.dumps(labels,separators=(',',':')),flush=True)
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
