"""Choose new separated compression witnesses and release all three Cartesian components on both caps of the actual fifth sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_change_both_full_spatial_caps_at_a_true_macroscopic_two_landmark_waist_step_while_preserving_their_witness as response
from r940_change_both_full_spatial_caps_at_a_true_macroscopic_two_landmark_waist_step_while_preserving_their_witness import Bank,World,Fit,norm,spec,curvature

class CompleteBank(Bank):
    def __init__(self,w,ns,mm):
        super().__init__(w,ns,mm)
        terms=[(a,m,h) for a in range(3) for m in range(mm+1) for h in range(2 if m else 1)]
        self.ax,self.mode,self.cs=np.array(terms).T;self.q=np.minimum(3,self.mode);self.nc=self.nrad*len(terms)

def compression_pair(f,azi,rad):
    i=int(np.argmin(abs(f.y-rad)));js=[int(np.argmin(abs(np.angle(np.exp(1j*(f.th-u)))))) for u in (azi,azi+np.pi)]
    f.mark=[(0,i,js[0]),(1,i,js[1])];f.C=[];seen=[]
    for side,(sg,i,j) in enumerate(f.mark):
        raw=f.radv[i,:,None]*f.r[i]**f.bank.q*f.cosine[j]
        W=np.stack([(raw*(f.bank.ax==k)).ravel() for k in range(3)])
        ref=np.array([1,1,1-2*sg]);f.C.append((1-2*side)*ref[:,None]*W);seen.append(ref*f.x[i,j])
    f.refdist=float(norm(seen[0]-seen[1]))
    return [[int(sg),float(f.y[i]),float(f.th[j])] for sg,i,j in f.mark]
def difference(f,cs):
    a=[]
    for sg,i,j in f.mark:
        ref=np.array([1,1,1-2*sg]);a.append(ref*f.X[sg][i,j])
    return a[0]-a[1]+sum(v@c for v,c in zip(f.C,cs))
def bending(f):
    # A world-vector Hessian fairness metric in the fixed, rotational initial material.
    # Evaluate finite normal curvature independently after the actual solve.
    y=f.y;r=f.r;d=f.d;b=f.bank;k=b.q;m=b.mode
    rad=b.rad(y)[:,3:];rad1=b.rad(y,1)[:,3:];rad2=b.rad(y,2)[:,3:]
    fre=np.exp(1j*np.outer(f.th,m))*np.where(b.cs,-1j,1);H=sparse.lil_matrix((b.nc,b.nc))
    for i,Y in enumerate(y):
        if not 0<Y<.999999:continue
        R=r[i];sr=-2*Y**3/R;srr=-6*Y**2/R-4*Y**6/R**3
        v=np.minimum(1e-5,min(Y,1-Y)*.1)
        def reg(t):
            mr=f.w.mass(np.array([t]))[0];return 2*np.sqrt(t**6/(1-t**4)+mr**2)
        aa=reg(Y);ap=(reg(Y+v)-reg(Y-v))/(2*v);ids=np.flatnonzero((rad[i]!=0)|(rad1[i]!=0)|(rad2[i]!=0))
        B=rad[i,ids,None];D=rad1[i,ids,None];DD=rad2[i,ids,None]
        Rk=R**k;R1=k*R**(k-1)*sr;R2=k*(k-1)*R**(k-2)*sr**2+k*R**(k-1)*srr
        v0=B*Rk;v1=D*Rk+B*R1;v2=DD*Rk+2*D*R1+B*R2
        h1=(v2-v1*(ap/aa))/aa**2;h2=(v1/R-sr*v0/R**2)/aa
        h3=-m*m*v0/R**2+sr*v1/(aa**2*R)
        for ax in range(3):
            ii=np.flatnonzero(b.ax==ax);cols=(ids[:,None]*len(m)+ii).ravel()
            def rows(F,a):return (a[:,None,ii]*F[:,ii][None,:,:]).reshape(len(f.th),-1)
            T=np.concatenate((rows(h1,fre.real),np.sqrt(2)*rows(h2,(1j*m*fre).real),rows(h3,fre.real)),axis=0)
            H[np.ix_(cols,cols)]+=T.T@T
    return H.tocsc()
def fit(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');responsefile,=root.rglob('waist-response-41-19.npz')
    w=World(world);old=Bank(w,41,19);load=np.load(responsefile)['load'];coef=np.zeros(old.nc)
    response.Bank=CompleteBank
    t=.002;ns=16;mm=9;y=np.r_[0.,(np.arange(71)+.411)/71,1.];th=(np.arange(91)+.391)*2*np.pi/91
    f=Fit(w,old,load,coef,y,th,t,ns,mm);S=bending(f);n=f.bank.nc;I=sparse.eye(n,format='csc')
    yh=np.r_[0.,(np.arange(163)+.473)/163,1-1e-8,1.];uh=(np.arange(177)+.781)*2*np.pi/177
    g=Fit(w,old,load,coef,yh,uh,t,ns,mm);summary=[]
    for case,(rad,azi,bend) in enumerate(((.76,.1,.00003),(.85,.8,.00003),(.91,1.50,.00003))):
        points=compression_pair(f,azi,rad);cs=[np.zeros(n),np.zeros(n)];history=[]
        for fraction in (.10,.25,.45,.65,.85,1.):
            decrease=1.27*fraction;goal=f.refdist-decrease
            if f.refdist-1.27<.43:raise ValueError('selected terminal pair would violate the conservative rolling reach test')
            for it in range(5):
                cur,P,Q=f.evaluate(cs);dv=difference(f,cs);d=float(norm(dv));N=dv/d
                # Gram plus world curvature fairness and a real scalar chord loss; endpoint orientation remains free.
                strength=4e4;damp=1e-4;A=[];z=[];cost=sum(c@(S@c) for c in cs)
                for side in (0,1):
                    D,h=f.matrix(P[side],Q[side]);B=D+bend*S;sc=1/np.sqrt(np.maximum(B.diagonal(),1e-12));ds=sparse.diags(sc)
                    L=splu((ds@B@ds+damp*I).tocsc());row=N@f.C[side];h-=bend*S@cs[side]
                    A.append(sc*L.solve(sc*h));z.append(sc*L.solve(sc*row))
                val=(d-goal)+sum((N@f.C[i])@A[i] for i in (0,1));den=1/strength+sum((N@f.C[i])@z[i] for i in (0,1))
                direction=[u-v*val/den for u,v in zip(A,z)]
                measure=2*len(y)*len(th)*cur['rms']**2+bend*cost+strength*(d-goal)**2
                ok=False
                for j in range(10):
                    alpha=2.**-j;cp=[c+alpha*dlt for c,dlt in zip(cs,direction)]
                    rep=f.evaluate(cp)[0];dist=float(norm(difference(f,cp)));new=2*len(y)*len(th)*rep['rms']**2+bend*sum(c@(S@c) for c in cp)+strength*(dist-goal)**2
                    if new<measure*(1-1e-8):
                        cs=cp;ok=True;break
                history.append([fraction,it,ok,alpha,f.refdist-float(norm(difference(f,cs))),f.evaluate(cs)[0]['peak']])
                if not ok:break
            print('COMPRESSION TARGET STEP',case,fraction,history[-1],flush=True)
        fin=f.evaluate(cs)[0];held=g.evaluate(cs)[0];ks=curvature(w,old,load,coef,f.bank,cs,t)
        row=dict(case=case,physical_locus=points,initial_chord=f.refdist,actual_end_chord=float(norm(difference(f,cs))),held=held,train=fin,interior_curvature=ks,accepted=sum(a[2] for a in history),ncolumns=2*n)
        np.savez_compressed(out/('actual-compression-case-'+str(case)+'.npz'),upper=cs[0],lower=cs[1],t=t,h=load,spans=ns,angular_order=mm,marks=points)
        (out/('compression-case-'+str(case)+'.json')).write_text(json.dumps(dict(summary=row,history=history),separators=(',',':'),allow_nan=False))
        print('COMPLETE NEW COMPRESSION',json.dumps(row,separators=(',',':')),flush=True)
if __name__=='__main__':fit(*map(Path,sys.argv[1:3]))
