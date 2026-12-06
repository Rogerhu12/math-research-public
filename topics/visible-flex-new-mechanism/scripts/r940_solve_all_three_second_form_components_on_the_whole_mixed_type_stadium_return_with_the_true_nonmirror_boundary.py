"""Solve relative Codazzi and nonlinear Gauss on the whole fixed return.

All three covariant components are free in the interior. The genuine shifted
six-jet fixes their common boundary values. A separate Cartesian development
tests the candidate; the virtual shape-form residual alone is insufficient.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from scipy.sparse.linalg import spsolve
import belt,curved
from rounding import per,mat

def blocks(A,data,outline):
    n=A.n;rows=len(outline);size=n*rows
    base=np.stack([np.asarray(obj[6]).T for obj in data])
    G=np.array([obj[7].transpose(2,0,1) for obj in data]).reshape(size,3,2)
    diag=lambda z:sp.diags(z.flatten(),format='csr')
    angular=sp.csr_matrix((n,n))
    for k,c in ((-2,1),(-1,-8),(1,8),(2,-1)):
        angular+=sp.csr_matrix((np.full(n,c*n/(12*belt.PERIOD)),(np.arange(n),(np.arange(n)+k)%n)),shape=(n,n))
    ds=sp.kron(sp.eye(rows),angular,format='csr')
    edge=sp.diags([-1,1],[0,1],shape=(rows-1,rows))
    w=np.sqrt(np.diff(outline)/np.mean(np.diff(outline)))
    dy=sp.kron(sp.diags(w/np.diff(outline))@edge,sp.eye(n),format='csr')
    av=sp.kron(sp.diags(w/2)@abs(edge),sp.eye(n),format='csr')
    A0=G[:,1,0];B0=G[:,1,1]-G[:,0,0];C0=-G[:,0,1]
    A1=G[:,2,0];B1=G[:,2,1]-G[:,1,0];C1=-G[:,1,1]
    C=sp.bmat([[dy-av@diag(A0),-av@(ds+diag(B0)),-av@diag(C0)],
               [-av@diag(A1),dy-av@diag(B1),-av@(ds+diag(C1))]],format='csr')
    # Positive radial velocity and actual arclength set derivative scales.
    lap=sp.csr_matrix((n,n))
    for k,c in ((-1,1),(0,-2),(1,1)):
        lap+=sp.csr_matrix((np.full(n,c*(n/belt.PERIOD)**2),(np.arange(n),(np.arange(n)+k)%n)),shape=(n,n))
    reg1=sp.vstack([.04*sp.kron(sp.eye(rows),lap),.12*dy,.02*sp.eye(size)],format='csr')
    reg=sp.block_diag([reg1]*3,format='csr')
    area2=np.concatenate([obj[-1]**2 for obj in data])
    return C,reg,base,area2

def shape(A,outline,data,cut,boundary,directory,initial,penalties):
    n=A.n;rows=len(outline);size=rows*n
    C,reg,base,area2=blocks(A,data,outline);ref=base.reshape(size,3).T
    x=initial.copy().reshape(3,rows,n);x[:,0,:]=boundary.T;x=x.reshape(-1)
    free=np.tile(np.arange(size)>=n,3);Cfree=C[:,free];Rf=reg[:,free]
    CTC=Cfree.T@Cfree;RTR=Rf.T@Rf
    def evalz(x,mu):
        dl,dm,dn=x.reshape(3,size);l,m,t=ref
        ga=(t*dl+l*dn-2*m*dm+dl*dn-dm*dm)/area2
        cod=C@x;regval=reg@x
        return ga,cod,regval,float((cod@cod+ga@ga+mu**2*(regval@regval))/size)
    logs=[]
    for j,mu in enumerate(penalties):
        for it in range(5):
            ga,cod,regval,v=evalz(x,mu)
            dl,dm,dn=x.reshape(3,size);l,m,t=ref
            J=sp.hstack([sp.diags(vv/area2) for vv in (t+dn,-2*(m+dm),l+dl)],format='csr')[:,free]
            F=CTC+J.T@J+mu**2*RTR+1.e-11*sp.eye(J.shape[1])
            step=spsolve(F.tocsc(),-(J.T@ga+Cfree.T@cod+mu**2*(Rf.T@regval)))
            winner=None
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                test=x.copy();test[free]+=alpha*step
                if np.max(abs(test))<50 and evalz(test,mu)[-1]<v*(1+1e-14):
                    winner=(alpha,test);break
            logs.append(dict(stage=j,mu=mu,it=it,objective=v,maximum_gauss=float(max(abs(ga))),
                codazzi_rms=float(np.sqrt(np.mean(cod*cod))),amp=float(max(abs(x))),
                step=winner[0] if winner else 0.))
            if winner is None:break
            old=x;x=winner[1]
            if np.max(abs(x-old))<1.e-9:break
        field=x.reshape(3,rows,n).transpose(1,2,0)
        np.savez_compressed(directory/f'virtual-stage-{j}.npz',s=A.s,y=outline,delta_II=field)
    return logs,x.reshape(3,rows,n).transpose(1,2,0),base

def actual(A,t,delta,R,inc,cut,bg):
    X0,P,Q,N,p,q,D,conn,PP,PQ,QQ,area=A.at(t)
    Xb,Pb,Qb,_,_,_,_,_,PPb,PQb,_,_=bg
    V=mat(R,Q);dl,dm,dn=delta.T
    om=np.cross(dm[:,None]*p+dn[:,None]*q,N)
    VV=mat(R,QQ+np.cross(om,Q))
    X=cut[:,0]+(X0-Xb)+inc
    Ps=cut[:,1]+(P-Pb)+A.ds(inc);Pss=cut[:,3]+(PP-PPb)+A.ds(inc,2)
    Pst=cut[:,4]+(PQ-PQb)+A.ds(V-cut[:,2]-(Q-Qb))
    Cr=np.cross(Ps,V);ar=np.linalg.norm(Cr,axis=1);norm=Cr/ar[:,None]
    l=per(Pss,norm);m=per(Pst,norm);k=per(VV,norm)
    uu=per(Ps,Ps);uv=per(Ps,V);vv=per(V,V)
    H=(l*vv+k*uu-2*m*uv)/(2*ar*ar);K=(l*k-m*m)/(ar*ar)
    kap=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    spd=np.linalg.norm(P,axis=1);e=Ps/spd[:,None]
    f=(V-e*per(Q,P/spd[:,None])[:,None])/(area/spd)[:,None]
    a=per(e,e)-1;b=per(f,f)-1;c=per(e,f)
    spec=abs((a+b)/2)+np.hypot((a-b)/2,c)
    virtual=np.asarray(D).T+delta;ii=np.column_stack((l,m,k))
    diag=dict(v=t,gram=float(max(spec)),peak=float(max(kap)),min_area=float(min(ar/area)),
      angular_frame=float(np.linalg.norm(Ps-mat(R,P),axis=1).max()),
      max_actual_II_minus_virtual=float(np.max(abs(ii-virtual))),
      min_target_bss=float(min(virtual[:,0])))
    return np.stack((X,Ps,V,Pss,Pst,VV),axis=1),norm,diag

def develop(A,outline,deltas,cut,boundary_state,out,substeps):
    spline=CubicSpline(outline,deltas,axis=0)
    bg=A.at(outline[0]);R=boundary_state[:,2:11].reshape(A.n,3,3).copy()
    inc=np.zeros((A.n,3));qq=np.eye(3)[None];hist=[];frames=[];normals=[];states=[]
    for i,t in enumerate(outline):
        F,N,diag=actual(A,float(t),deltas[i],R,inc,cut,bg)
        hist.append(diag);frames.append(F);normals.append(N)
        states.append(np.column_stack((deltas[i,:,:2],R.reshape(A.n,9),F[:,0]-cut[:,0])))
        if i+1==len(outline):break
        h=(outline[i+1]-t)/substeps
        for a in range(substeps):
            mid=float(t+h*(a+.5));d=spline(mid)
            X,P,Q,N,p,q,*_=A.at(mid)
            omega=np.cross(d[:,1,None]*p+d[:,2,None]*q,N)
            half=Rotation.from_rotvec(h*omega/2).as_matrix()
            inc+=h*mat(R@half-qq,Q);R=R@half@half
    np.savez_compressed(out,s=A.s,y=outline,actual_six=frames,actual_normal=normals,states=states,delta=deltas)
    return hist

def main(args):
    phase,n,level,num,case=args;phase=float(phase);n=int(n);level=int(level);case=int(case)
    A=curved.Return('retained/d180-phase0-whole-upper.npz',n,max(8,n//4))
    cuts=np.array([.30,.34,.94,.98,1.22,1.34]);count=np.array([3,19,3,9,7])*level
    outline=np.unique(np.concatenate([np.linspace(a,b,c+1) for (a,b),c in zip(zip(cuts,cuts[1:]),count)]))
    data=[A.at(float(v)) for v in outline];bg=data[0]
    state,cut=curved.start(A,'retained/d180-phase'+num+'-negative-belt.npz',.32*phase/.95)
    X,P,Q,N,p,q,D,conn,PP,PQ,QQ,ar=bg
    rn=np.cross(cut[:,1],cut[:,2]);rn/=np.linalg.norm(rn,axis=1)[:,None]
    boundary=np.column_stack([per(cut[:,i],rn)-b for i,b in zip((3,4,5),D)])
    directory=Path('out');directory.mkdir(exist_ok=True)
    # All boundary components are immobile. The second seed pulls interior curvatures toward the reference progressively.
    decay=0. if case==0 else 3.
    initial=(np.exp(-decay*(outline-outline[0]))[:,None,None]*boundary[None]).transpose(2,0,1)
    penalties=(.008,.002,.0005) if case==0 else (.006,.001,.00025)
    logs,field,base=shape(A,outline,data,cut,boundary,directory,initial,penalties)
    hist=develop(A,outline,field,cut,state,directory/'entire-actual-material-surface-and-target-fields.npz',6)
    second=develop(A,outline,field,cut,state,directory/'independent-twelve-substep-physical-shape.npz',12)
    report=dict(phase=phase,n=n,radial=len(outline),case=case,shape_iterations=logs,
                max_gram=max(r['gram'] for r in second),actual_peak=max(r['peak'] for r in second),
                worst_angular_frame=max(r['angular_frame'] for r in second),
                angular_shift_error=A.shift_error,coarse_actual=hist,fine_actual=second,
                actual_unprescribed_edge_chord=float(np.linalg.norm(
                    np.load(directory/'independent-twelve-substep-physical-shape.npz')['actual_six'][-1,0,0]-
                    np.load(directory/'independent-twelve-substep-physical-shape.npz')['actual_six'][-1,n//2,0])))
    (directory/'full-boundary-value-result.json').write_text(json.dumps(report,indent=2))
    print('ACTUAL_WHOLE_STRONG_BVP',json.dumps(dict(phase=phase,n=n,radial=len(outline),case=case,
        gram=report['max_gram'],peak=report['actual_peak'],end=second[-1],
        virtual=logs[-1],shortest_return_edge_pair=report['actual_unprescribed_edge_chord'])),flush=True)
if __name__=='__main__':main(sys.argv[1:])
