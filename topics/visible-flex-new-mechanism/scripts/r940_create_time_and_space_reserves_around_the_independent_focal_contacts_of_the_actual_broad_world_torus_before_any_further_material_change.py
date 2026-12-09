"""Restore geometry on the actual broad physical candidate. Recover its omitted
contacts, refine them in time and on the surface, and solve the new world
directions against the saved full metric and both signed rolling balls."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from scipy.spatial import cKDTree
from registered_world_density_fit import Base,physical
from coupled_broad_physical_world_and_density import Station as BroadStation
from moving_quadratic_world_recovery import Slice,frame,bowl
from registered_period_return import chart,mix,lift_inverse
from canonical_joint_normal import material,report
from period_focal_repair import RAD,CAP
from wide_physical_endpoints import time_pair


def true(w,t,x):
    return physical(w.f,t,x,mix(t,w.shape['times'],w.shape['control']))


def separated(rows,limit,space=.035,dt=.28):
    out=[]
    for row in sorted(rows,key=lambda r:-r[1]):
        if any(abs(r[0]-row[0])<dt and np.linalg.norm((r[2:4]-row[2:4]+.5)%1-.5)<space for r in out):continue
        out.append(np.array(row))
        if len(out)>=limit:break
    return np.asarray(out)


def discover(w):
    z=w.shape;old=z['independent'];ft=z['independent_feet']
    tmp=np.column_stack((old[:,0],old[:,3],ft[:,1:3]))
    seeds=separated(tmp,14,.029,.24);base=material((47,53),.67)
    area0=frame(true(w,0.,base))[1].mean();trace=[]
    for dt,du in ((.0062,.0073),(.0017,.0020)):
        rows=[]
        dirs=np.indices((5,5)).reshape(2,-1).T-2
        for t0,score,x,y in seeds:
            for t in np.unique(np.clip(t0+np.array([-1.,0.,1.])*dt,0.,1.)):
                q=(np.array([x,y])+dirs*du)%1
                W=true(w,float(t),np.vstack((base,q)))
                N,rho,g,k,V=frame(W);scale=np.sqrt(area0/rho[:len(base)].mean())
                values=np.max(abs(k[len(base):]),axis=1)*RAD/scale
                j=np.argmax(values);rows.append([t,values[j],*q[j]])
        trace.extend(rows);seeds=separated(np.vstack((rows,seeds)),14,.025,.22)
    return np.array(trace),seeds


class Contact(Slice):
    period=BroadStation.period
    def __init__(self,w,t,base,shape,extras,labels,angles):
        self.t=t;self.shape=shape;self.n=len(base);B=mix(t,w.f.tp,w.f.R);shift=mix(t,w.f.tp,w.f.offset)
        mark=lift_inverse(w.f.codes+shift,B)[0] if t in (0.,1.) else np.empty((0,2))
        self.q=np.vstack((base,extras,mark));self.mark_ids=np.arange(len(self.q)-len(mark),len(self.q))
        self.W=true(w,t,self.q);u,J=chart(self.q,B)
        H=J.transpose(0,2,1)@w.B@J*np.exp(w.scalar((u-shift)%1)[0])[:,None,None]
        self.Q=np.linalg.inv(np.linalg.cholesky(H));a=true(w,t,labels)
        n=np.cross(a[:,1],a[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];e=a[:,1]/np.linalg.norm(a[:,1],axis=1)[:,None];v=np.cross(n,e)
        tree=cKDTree(self.W[:,0]);self.dr=[]
        for i,theta in enumerate(angles):
            first=np.cos(theta)*e[i]+np.sin(theta)*v[i];perp=np.cross(n[i],first)
            for h,dir in ((.14,first),(.22,first),(.17,perp),(.27,(first+perp)/np.sqrt(2))):
                ids=np.array(tree.query_ball_point(a[i,0],h),int)
                self.dr.append((ids,bowl(self.W[ids],a[i,0],dir,h),n[i]))


class Bank:
    def __init__(self,w,ts,shape,offset,extra,labels,angles,knots):
        base=material(shape,offset);self.ns=len(base);extra=np.unique(np.round(extra%1,12),axis=0)
        self.st=[Contact(w,float(t),base,shape,extra,labels,angles) for t in ts]
        self.A0=frame(self.st[0].W)[1][:len(base)].mean();self.knots=knots
    def price(self,C,cap,grad=False):
        vals=[];ends=[];feet=[];matrix=[];rhs=[]
        for node in self.st:
            i,h=time_pair(node.t,self.knots);c=(1-h)*C[i]+h*C[i+1]
            ret=node.eval(c,self.A0,grad);vals.append([node.t,*ret[0]]);feet.append([node.t,*ret[2]])
            if node.t in (0.,1.):ends.append(ret[1])
            if grad:
                g,y,k=ret[3:];n=C.shape[1];M=np.zeros((len(y),C.size+1));M[:,i*n:(i+1)*n]=(1-h)*g;M[:,(i+1)*n:(i+2)*n]=h*g
                M[k!='metric',-1]=-1;matrix.extend(M);rhs.extend(np.where(k=='metric',cap,0.)-y)
        return np.array(vals),ends,np.asarray(feet),np.asarray(matrix),np.asarray(rhs)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=Base(p);trace,seeds=discover(w)
    d=w.shape;v=d['independent'];ft=d['independent_feet']
    # Preserve the signs and the tangent frame at smoothly transported material
    # centers. A principal eigenvector is chosen only at its fixed anchor time.
    bank=separated(np.vstack((seeds,np.column_stack((v[:,0],v[:,3],ft[:,1:3])),
        np.column_stack((v[:,0],v[:,4],ft[:,3:5])))),23,.024,2.)
    labels=bank[:,2:4];angles=[]
    for t,pk,qx,qy in bank:
        W=true(w,t,np.array([[qx,qy]]));N,ar,G,k,U=frame(W);j=np.argmax(abs(k[0]));q=U[0,:,j]@W[0,1:3]
        e=W[0,1]/np.linalg.norm(W[0,1]);angles.append(np.arctan2(q@np.cross(N[0],e),q@e))
    angles=np.array(angles);knots=np.unique(np.r_[np.linspace(0,1,11),seeds[:3,0]])
    extras=np.vstack((ft[:,1:3],ft[:,3:5],ft[:,5:7],trace[:,2:4],labels))
    kt=np.unique(np.r_[0,1,v[:,0],seeds[:,0],trace[np.argsort(trace[:,1])[-23:],0]])
    work=Bank(w,kt,(41,47),.49,extras,labels,angles,knots)
    ee=np.unique(np.r_[np.linspace(0,1,19),seeds[:8,0],(np.arange(35)+.743)/35])
    eye=Bank(w,ee,(59,67),.71,extras,labels,angles,knots)
    C=np.zeros((len(knots),4*len(labels)));hist=[];trust=.12
    def price(x):return x[0][:,2:].max(axis=0)
    parent=work.price(C,1);ep=eye.price(C,1);floor=max(parent[0][0,3:].max(),ep[0][0,3:].max());cap=max(price(parent)[0],price(ep)[0],.414)+.0012
    for it in range(7):
        a=work.price(C,cap,True);e=eye.price(C,cap,True)
        M=np.vstack((a[3],e[3]));rhs=np.r_[a[4],e[4]];vmax=max(price(a)[1:].max(),price(e)[1:].max())
        P=csr_matrix(M[:,:-1]);A=hstack((P,-P,csr_matrix(M[:,-1:])),format='csr');lim=np.full(C.size,trust);lim[:C.shape[1]]=0
        z=linprog(np.r_[np.full(C.size*2,1e-5),1.],A_ub=A,b_ub=rhs,
            bounds=[(0,v) for v in np.r_[lim,lim]]+[(.975,vmax+.0001)],method='highs')
        if not z.success:hist.append(dict(error=z.message));break
        ok=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((C+h*(z.x[:C.size]-z.x[C.size:-1]).reshape(C.shape))*2**40)/2**40
            r=work.price(y,cap);s=eye.price(y,cap);m=np.maximum(price(r),price(s));sg=np.minimum(w.f.signed(r[1]),w.f.signed(s[1]))
            if max(m[1:])<vmax-1.3e-6 and m[0]<=cap and min(sg)>.3004:
                C=y;hist.append(dict(step=it,fraction=h,peak=m.tolist(),signed=sg.tolist()));ok=True;break
        if not ok:trust*=.4;hist.append(dict(step=it,rejected=True))
        if ok and max(m[1:])<max(.9985,floor+3e-5):break
    r=work.price(C,cap);s=eye.price(C,cap);rf=np.vstack((r[2],s[2]));del work,eye
    he=np.unique(np.r_[0,1,seeds[:,0],trace[np.argsort(trace[:,1])[-12:],0],(np.arange(61)+.331)/61])
    other=Bank(w,he,(83,97),.897,np.vstack((extras,rf[:,1:3],rf[:,3:5],rf[:,5:7])),labels,angles,knots)
    op=other.price(C*0,cap);of=other.price(C,cap);hd=[]
    for node in other.st[::5]+[other.st[-1]]:
        c=mix(node.t,knots,C);hd.append([node.t,*node.period(c,False),*node.period(c*0,False)])
    hd=np.array(hd)
    np.savez_compressed(o/'localized_actual_focal_repair_after_the_broad_world_density_return.npz',
        centers=labels,angles=angles,time=knots,control=C,refined_parent_candidates=trace,
        work=r[0],eye=s[0],held=of[0],held_feet=of[2],held_before=op[0],periods=hd)
    result=dict(refined_parent_max=float(trace[:,1].max()),working_initial=price(parent).tolist(),eye_initial=price(ep).tolist(),
        accepted=hist,independent_parent=price(op).tolist(),independent_actual=price(of).tolist(),signed=w.f.signed(of[1]).tolist(),
        initial_immutable_sample_maximum=float(floor),physical_unknowns=C.size,initial_diameter_upper=CAP,initial_correction_zero=bool(np.all(C[0]==0)),sites=[len(other.st),len(other.st[0].q)],
        independent_period_change=np.max(abs(hd[:,1:3]-hd[:,3:]),axis=0).tolist())
    report(o,'actual_time_and_material_focal_repair_of_the_returned_global_world_and_density.json',result)
    print('actual contact recovery on the new broad density world',result,flush=True)
if __name__=='__main__':main()
