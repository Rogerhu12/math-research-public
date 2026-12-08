"""Move the actual exterior of the quartic-shoulder sphere while eliminating the full radial tensor over every native material circle."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy.optimize import linprog
from joined_material import member
from whole_ray_connector import Ring
from new_quartic_world import OldWorld,CompleteWorld
from original_mass_vectors import angular_d


class PositionShoulder:
    def __init__(self,folder,base):
        with np.load(member(folder,'nominal-waist-quartic-area-development-from-z-zero-through-078.npz')) as f:
            v=f['z'];self.u=f['material_angle'];W=f['six_u_z'];lam=float(f['lambda_area']);l=f['physical_l']
        G,T,A=base.gfun(base.R*self.u);self.g=(G,base.R*T,base.R**2*A)
        d=np.zeros(3);d[1]=1.
        J=np.sqrt(1+lam**2*v**4/6);j=lam**2*v**3/3
        Y=W[:,0]-G-(base.h+l)[:,None,None]*d
        V=W[:,2]-d/J[:,None,None]
        VV=W[:,5]+(j/J**3)[:,None,None]*d
        # Interpolate a single displacement and its depth jets, then actually differentiate in longitude.
        Y[0]=0.;V[0]=0.;VV[0]=0.
        self.P=BPoly.from_derivatives(v,[np.stack((a,b,c)) for a,b,c in zip(Y,V,VV)])
        self.h=base.h;self.lam=lam
        self.w=np.arange(len(self.u)//2+1)
        self.lfun=BPoly.from_derivatives(v,[[ll,1/jj,-jl/jj**3] for ll,jj,jl in zip(l,J,j)])
    def array(self,v):
        Y=self.P(v);V=self.P(v,1);VV=self.P(v,2);d=np.array([0.,1.,0.])
        D=lambda x,k:np.fft.irfft(np.fft.rfft(x,axis=0)*(1j*self.w[:,None])**k,n=len(x),axis=0)
        G,T,A=self.g
        return np.stack((G+(self.h+self.lfun(v))*d+Y,T+D(Y,1),self.lfun(v,1)*d+V,
                         A+D(Y,2),D(V,1),self.lfun(v,2)*d+VV))


class Design:
    def __init__(self,old):
        self.old=old;self.a=.43;self.b=2.1
        interior=np.array([.455,.485,.525,.58,.66,.80,1.,1.33,1.73])
        t=np.r_[np.full(4,self.a),interior,np.full(4,self.b)]
        self.rad=BSpline(t,np.eye(len(t)-4),3)
        self.m=np.arange(1,9);self.count=(len(t)-10)*(1+2*len(self.m))+old.W.count
    def evaluate(self,t,u):
        nr=self.rad.c.shape[0]-6;na=1+2*len(self.m)
        zeros=np.zeros((6,len(u),nr*na));Bcap=np.zeros((6,len(u),self.old.W.count))
        if self.a<t<self.b:
            a=[self.rad(t,i)[3:-3] for i in range(3)]
            c=np.cos(np.outer(u,self.m));s=np.sin(np.outer(u,self.m))
            y=[np.c_[np.ones(len(u)),c,s],np.c_[np.zeros(len(u)),-s*self.m,c*self.m],
               np.c_[np.zeros(len(u)),-c*self.m**2,-s*self.m**2]]
            def bx(i,j):return (a[i][None,:,None]*y[j][:,None,:]).reshape(len(u),-1)
            zeros=np.stack((bx(0,0),bx(0,1),bx(1,0),bx(0,2),bx(1,1),bx(2,0)))
        if t>self.old.ring.w+1e-13:
            r,dr,dd=self.old.radius(t)
            if r>1e-7:
                b,br,bh,brr,brh,bhh=self.old.W.design(r,u)
                Bcap=np.stack((b,r*bh,dr*br,r*r*bhh-r*br,dr*(r*brh+bh),dr*dr*brr+dd*br))
        return np.concatenate((zeros,Bcap),axis=2)


def aligned_vectors(A,B):
    L=np.linalg.inv(np.linalg.cholesky(B))
    el,vec=np.linalg.eigh(L@A@L.swapaxes(-1,-2))
    return el,L.swapaxes(-1,-2)@vec


class RingRow:
    def __init__(self,t,F,B,ori,r,ray):
        self.t=t;self.F=F;self.B=B;self.ori=ori;self.r=r;self.ray=ray
    def evaluate(self,coef,keep=False):
        F=self.F+self.B@coef
        X,U,V,UU,UV,VV=F
        G=np.einsum('aij,bij->iab',F[1:3],F[1:3])
        cr=np.cross(U,V)
        ar=np.linalg.norm(cr,axis=-1)
        if ar.min()<1e-9:return None
        N=self.ori*cr/ar[:,None]
        II=np.asarray([np.sum(N*y,axis=1) for y in (UU,UV,UV,VV)]).T.reshape(-1,2,2)
        kval,kv=aligned_vectors(II,G)
        logv,lv=aligned_vectors(G,G.mean(axis=0))
        logs=np.log(logv);focus=self.r*abs(kval)
        out=np.array([abs(logs).max(),focus.max(),2*np.linalg.norm(X,axis=1).max(),((N*(X-self.r*N))@self.ray).min(),
                      ar.min(),np.mean(logs**2)])
        if keep:
            self.V=(F,G,N,kv,kval,lv,logv,logs,focus)
        return out
    def cuts(self,scale,kind,ids,sg):
        F,G,N,kv,kval,lv,logv,logs,focus=self.V
        X,U,V,UU,UV,VV=F;B,Bu,Bt,Buu,But,Btt=self.B
        if kind=='metric':
            gbar=np.stack([2*np.einsum('id,ik->kd',U,Bu),
                            np.einsum('id,ik->kd',V,Bu)+np.einsum('id,ik->kd',U,Bt),
                            2*np.einsum('id,ik->kd',V,Bt)])/len(U)
        ret=[]
        for i,j in ids:
            p,q=(lv if kind=='metric' else kv)[i,:,j]
            direction=p*U[i]+q*V[i];s1=p*Bu[i]+q*Bt[i]
            dG=2*s1[:,None]*direction
            if kind=='metric':
                vec=np.sign(logs[i,j])*(dG/logv[i,j]-(p*p*gbar[0]+2*p*q*gbar[1]+q*q*gbar[2]))
                old=abs(logs[i,j])
            else:
                d2=p*p*UU[i]+2*p*q*UV[i]+q*q*VV[i]
                gamma=np.linalg.solve(G[i],np.array([U[i]@d2,V[i]@d2]))
                dd=p*p*Buu[i]+2*p*q*But[i]+q*q*Btt[i]-gamma[0]*Bu[i]-gamma[1]*Bt[i]
                vec=self.r*np.sign(kval[i,j])*(dd[:,None]*N[i]-kval[i,j]*dG)
                old=focus[i,j]-1
            ret.append((old,(scale[:,None]*vec).ravel()))
        return ret


def whole(rows,c,keep=False):
    m=[r.evaluate(c,keep) for r in rows]
    if any(x is None for x in m):return np.array([1e6,1e6,100,-100,0.,1e6])
    m=np.array(m)
    return np.array([m[:,0].max(),m[:,1].max(),m[:,2].max(),m[:,3].min(),m[:,4].min(),m[:,5].mean()**.5])


def direction(rows,c,m,scale,importance):
    n=c.size
    A=[];b=[]
    for kind in ('curvature','metric'):
        vals=[r.V[-1] if kind=='curvature' else abs(r.V[-2]) for r in rows]
        peak=max(v.max() for v in vals)
        entries=[]
        for h,v in enumerate(vals):
            for i,j in zip(*np.where(v>=.64*peak)):entries.append((v[i,j],h,i,j))
        chosen={}
        for _,h,i,j in sorted(entries)[-210:]:
            group=(int(h),int(i)//4,int(j))
            chosen[group]=(int(i),int(j))
        # Each complete orbit also contributes its worst angle when it can become newly active.
        for h,v in enumerate(vals):
            i,j=np.unravel_index(v.argmax(),v.shape)
            if v[i,j]>.65*peak:chosen[(h,i//4,j)]=(i,j)
        focal=kind=='curvature';den=max(.08,m[1]-1) if focal else max(.10,m[0])
        for h,row in enumerate(rows):
            ids=[ij for (k,_,_),ij in chosen.items() if k==h]
            for val,grad in row.cuts(scale,kind,ids,0):
                a=np.zeros(2*n+2);a[:n]=grad/den;a[n:2*n]=-a[:n];a[-2 if focal else -1]=-1.
                A.append(a);b.append(-val/den)
    cost=np.r_[np.full(2*n,.00004),importance,1.]
    res=linprog(cost,A_ub=np.array(A),b_ub=np.array(b),bounds=[(0.,1.)]*(2*n)+[(0.,None),(0.,None)],method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return (res.x[:n]-res.x[n:2*n]).reshape(c.shape)*scale[:,None]


def grid(base,S,old,D,n,radial):
    u=2*np.pi*np.arange(n)/n
    a=np.unique(np.r_[np.linspace(0,.43,max(7,radial//10)),np.linspace(.43,.82,radial),np.linspace(.82,1.5,radial//3),
                      old.coord(np.linspace(.005,1,radial)),old.coord(old.W.breaks[old.W.breaks>0]),.45,.60])
    ans=[]
    for t in a:
        F=S.raw(float(t),u)
        ans.append(RingRow(t,F,D.evaluate(t,u),-base.ori,.955,np.array([.18124353749,.22895886060,2.5897976019])))
    return ans


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(inp/str(cfg['parent_archive']),cfg['parent_member'])) as f:z={k:f[k] for k in f}
    base=Ring(z,inp,4096);base.initialize_chart(inp);old=OldWorld(base)
    shoulder=PositionShoulder(inp/str(cfg['quartic_archive']),base)
    S=CompleteWorld(old,shoulder,.43,.60,0.)
    D=Design(old);work=grid(base,S,old,D,64,54);held=grid(base,S,old,D,128,109)
    c=np.zeros((D.count,3))
    # The hard central band and pole point are unchanged by every physical basis function.
    size=np.zeros(D.count)
    for row in work:
        # Normalize by derivative and covariant Hessian sizes on each active row.
        X,U,V,UU,UV,VV=row.F;P=row.B;G=np.einsum('aij,bij->iab',row.F[1:3],row.F[1:3]);iG=np.linalg.inv(G)
        for F2,Y2,aa,bb in ((UU,P[3],0,0),(UV,P[4],0,1),(VV,P[5],1,1)):
            gamma=(iG@np.stack(((U*F2).sum(1),(V*F2).sum(1)),axis=1)[:,:,None])[:,:,0]
            cov=Y2-gamma[:,0,None]*P[1]-gamma[:,1,None]*P[2]
            size=np.maximum(size,(abs(cov)*np.sqrt(iG[:,aa,aa]*iG[:,bb,bb])[:,None]).max(axis=0))
    scale=.25/np.maximum(size,.6)
    hm=whole(held,c);history=[]
    probe=min(work,key=lambda row:abs(row.t-.55))
    probe.evaluate(c,True)
    rng=np.random.default_rng(731);v=rng.normal(size=c.shape);v/=np.linalg.norm(v)
    dc=scale[:,None]*v;eps=2e-5
    audit=[]
    for kind in ('metric','curvature'):
        k=-2 if kind=='metric' else -1
        probe.evaluate(c,True)
        ii,jj=np.unravel_index(abs(probe.V[k]).argmax(),probe.V[k].shape)
        old,grad=probe.cuts(scale,kind,[(ii,jj)],0)[0]
        fp=probe.evaluate(c+eps*dc,True)
        a=abs(probe.V[k][ii,jj])
        fm=probe.evaluate(c-eps*dc,True)
        b=abs(probe.V[k][ii,jj])
        pd=float(grad@v.ravel());fd=float((a-b)/(2*eps))
        audit.append([kind,pd,fd,abs(pd-fd)])
        if abs(pd-fd)>2e-6*max(1.,abs(pd)):raise ArithmeticError(('whole actual focal/metric directional audit',audit))
    print('SIGNED_ACTUAL_CIRCULAR_AVERAGE_AND_FULL_FOCAL_SHAPE_DERIVATIVES',json.dumps(audit),flush=True)
    np.savez_compressed(out/'actual-initial-quartic-shoulder-exterior-focal-and-complete-orbit-field.npz',held_metrics=hm,
                        material_t=np.array([r.t for r in held]),all_sampled_row_diagnostics=np.array([row.evaluate(c) for row in held]))
    print('SINGLE_POSITION_TWO_JETS_FROM_THE_SAME_QUARTIC_EXTERIOR_AND_ALL_POLAR_ROWS',json.dumps(dict(held=hm.tolist(),columns=c.size)),flush=True)
    exchanges=0
    for it in range(cfg['iterations']+4):
        if len(history)>=cfg['iterations']:break
        wm=whole(work,c,True);possible=[]
        for imp in (1.,3.,.35):
            delta=direction(work,c,wm,scale,imp)
            for a in (1.,.5,.25,.125,.0625,.03125,.015625):
                nc=c+a*delta;v=whole(work,nc)
                if v[0]<wm[0] and v[1]<wm[1] and v[2]<9.62 and v[3]>.005:
                    possible.append((v[0]/wm[0]+v[1]/wm[1],a,imp,nc));break
        accepted=False;feedback=set()
        for _,a,imp,nc in sorted(possible,key=lambda x:x[0]):
            value=whole(held,nc,True)
            if value[0]>=hm[0]-1e-9 or value[1]>=hm[1]-1e-9 or value[2]>=9.62 or value[3]<=.005:
                for key in (-1,-2):
                    feedback.update(np.argsort([np.max(abs(row.V[key])) for row in held])[-9:].tolist())
                continue
            c=nc;hm=value;history.append(dict(step=it+1,alpha=a,weight=imp,held=value.tolist()))
            print('ACTUAL_WHOLE_WORLD_STEP_LOWERING_BOTH_CURVATURE_AND_THE_COMPLETE_ANGULAR_GRAM_DEFECT',json.dumps(history[-1]),flush=True)
            np.savez_compressed(out/'actual-world-coefficients-on-the-quartic-shoulder-exterior-and-the-interior-cap.npz',
                                coefficients=c,physical_basis_scale=scale,held_values=hm,material_t=np.array([r.t for r in held]))
            accepted=True;break
        if not accepted:
            if exchanges<4:
                if not feedback:
                    whole(held,c,True)
                    for key in (-1,-2):
                        feedback.update(np.argsort([np.max(abs(row.V[key])) for row in held])[-12:].tolist())
                extra=[held[i] for i in sorted(feedback) if held[i] not in work]
                if extra:
                    work.extend(extra);exchanges+=1
                    print('NEW_HELD_ORBIT_CONTACTS_BEFORE_ANOTHER_DIRECTION',it+1,len(extra),flush=True)
                    continue
            print('NO_QUALIFIED_NEW_WHOLE_EXTERIOR_STEP',it+1,flush=True);break
    (out/'actual-quartic-exterior-and-full-ring-gram-steps.json').write_text(json.dumps(history))


if __name__=='__main__':main()
