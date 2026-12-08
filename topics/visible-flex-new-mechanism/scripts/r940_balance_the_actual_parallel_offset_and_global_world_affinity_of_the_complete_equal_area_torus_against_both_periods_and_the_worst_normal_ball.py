"""Match both marked harmonic moduli while correcting true curvature and ordered ball contacts by parallel offsets and affinities."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import geometry as E
from harm_world import Periods
from joint_all import signed_witness
from affine_prior import D, matrix, quad, radius, baseworld

def tr(a):
    return a.swapaxes(-1,-2)

def forms(T,B):
    G=T@tr(T)
    shape=B@np.linalg.inv(G)
    N=np.cross(T[:,0],T[:,1])
    N/=np.linalg.norm(N,axis=1)[:,None]
    return T,N,-shape@T,B,shape@B

def raw(W):
    T=W[:,1:3]
    N=np.cross(T[:,0],T[:,1])
    N/=np.linalg.norm(N,axis=1)[:,None]
    B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    return W[:,0],forms(T,B)

class Physical:
    def __init__(self,w,C,g,t,integ,geo,mg):
        self.sh=integ.shape
        _,self.i=raw(baseworld(w,C,t,integ))
        self.X,self.f=raw(baseworld(w,C,t,geo))
        a=E.Registered(w,t,E.hats(t)@C,mg)
        n=np.cross(a.T[:,0],a.T[:,1])
        n/=np.linalg.norm(n,axis=1)[:,None]
        ii=np.einsum('pijd,pd->pij',a.H,n)
        self.m=forms(a.Ty,tr(a.K)@ii@a.K)
        self.MX=a.Y
        g0=E.Basis(mg.y,81,73,0).jets(g)[:,0]
        self.R=np.linalg.inv(np.linalg.cholesky(g0[:,[0,1,1,2]].reshape(-1,2,2)))

    def invariants(self,c,deriv=True):
        h=c[5];P=matrix(c[:5]);L=np.linalg.cholesky(P)
        t,_,dn,_,_=self.i
        t=(t+h*dn).reshape(*self.sh,2,3)
        u=Periods(t@L);H=u.H;det=np.sqrt(np.linalg.det(H));area=u.density.mean()
        v=np.array([np.log(H[0,0]/det),H[0,1]/det])
        if not deriv:return v,area
        dH=(np.array([[1/H[0,0],0],[0,0]])-.5*np.linalg.inv(H),np.array([[0.,.5],[.5,0.]])/det-.5*v[1]*np.linalg.inv(H))
        dG=dn.reshape(*self.sh,2,3)@P@tr(t)
        jac=[]
        for d in (*dH,None):
            if d is None:
                stress=.5*u.density[...,None,None]*u.inverse/area
            else:
                z=u.D@d@tr(u.D);inv=u.inverse
                stress=u.density[...,None,None]*(.5*np.einsum('...ij,...ij->...',z,inv)[...,None,None]*inv-inv@z@inv)
            force=np.einsum('pqai,pqab,pqbj->ij',t,stress,t,optimize=True)/u.density.size
            jac.append(np.r_[np.einsum('ij,kij->k',force,D),2*np.sum(dG*stress)/u.density.size])
        return v,area,np.asarray(jac)

    def spectrum(self,c,A0,with_rows=True):
        v,A,J=self.invariants(c);P=matrix(c[:5]);Pi=np.linalg.inv(P);L=np.linalg.cholesky(P)
        h=c[5];s=np.sqrt(A0/A)
        T,N,dn,B,III=self.f;X=self.X+h*N;T=T+h*dn;II=B-h*III
        npi=N@Pi;den=np.sqrt(np.sum(N*npi,axis=1))
        Y=s*X@L;normal=N@np.linalg.inv(L.T)/den[:,None]
        Q=np.linalg.inv(np.linalg.cholesky(T@P@tr(T)))
        e,u=np.linalg.eigh(Q@II@tr(Q))
        i=np.arange(len(e));j=np.argmax(abs(e),axis=1);foc=radius*abs(e[i,j])/(s*den)
        tree=cKDTree(Y);aa=[];bb=[]
        for sign in (-1,1):
            _,b=tree.query(Y+sign*radius*normal,k=8)
            a=np.repeat(i,8);b=b.ravel();ok=a!=b
            aa.append(a[ok]);bb.append(b[ok])
        a=np.concatenate(aa);b=np.concatenate(bb);d=X[a]-X[b]
        lengths=np.einsum('pi,ij,pj->p',d,P,d)
        nd=np.einsum('pi,pi->p',N[a],d)
        ball=2*radius*np.abs(nd)/(s*den[a]*lengths)
        MT,MN,Mdn,_,_=self.m;MT=MT+h*Mdn
        mg=self.R@(s*s*MT@P@tr(MT))@tr(self.R)
        lm,mu=np.linalg.eigh(mg);err=abs(lm-1)
        info=dict(H=v,A=A,s=s,J=J,focal=float(foc.max()),ball=float(ball.max()),metric=float(err.max()),
                  marks=s*(self.MX+h*MN)@L)
        if not with_rows:return info
        ff=np.argsort(foc)[-55:];bb=np.argsort(ball)[-100:]
        def ratio_rows(a,ch,dh,numer):
            xp=np.einsum('pi,ij,pj->p',ch,P,ch);v=npi[a]
            aff=.5*quad(v)/(den[a]**2)[:,None]-quad(ch)/xp[:,None]
            offset=numer-2*np.einsum('pi,ij,pj->p',dh,P,ch)/xp
            return np.column_stack((aff,offset))+.5*J[2]
        coeff=np.einsum('pji,pj->pi',Q[ff],u[ff,:,j[ff]])
        ch=np.einsum('pi,pij->pj',coeff,T[ff]);dh=np.einsum('pi,pij->pj',coeff,dn[ff])
        dii=-np.einsum('pi,pij,pj->p',coeff,III[ff],coeff)/e[ff,j[ff]]
        fr=foc[ff,None]*ratio_rows(ff,ch,dh,dii)
        aa=a[bb];dnn=N[aa]-N[b[bb]];cn=np.einsum('pi,pi->p',dnn,N[aa])/nd[bb]
        br=ball[bb,None]*ratio_rows(aa,d[bb],dnn,cn)
        ia,ik=np.unravel_index(np.argsort(err.ravel())[-45:],err.shape)
        coeff=np.einsum('pji,pj->pi',self.R[ia],mu[ia,:,ik])
        z=np.einsum('pi,pij->pj',coeff,MT[ia]);dz=np.einsum('pi,pij->pj',coeff,Mdn[ia])
        den0=np.einsum('pi,ij,pj->p',z,P,z)
        mr=np.column_stack((quad(z)/den0[:,None],2*np.einsum('pi,ij,pj->p',dz,P,z)/den0))-J[2]
        mr*= (np.sign(lm[ia,ik]-1)*lm[ia,ik])[:,None]
        return info,np.r_[foc[ff],ball[bb]],np.vstack((fr,br)),err[ia,ik],mr

def root(st,c,H):
    c=c.copy()
    for j in range(7):
        v,_,J=st.invariants(c);res=v-H
        if np.max(abs(res))<2e-11:break
        direction=np.linalg.lstsq(J[:2],-res,rcond=1e-11)[0]
        for power in range(7):
            q=c+direction*2.**(-power)
            if np.max(abs(q[:5]))>.070 or abs(q[5])>.045:continue
            z,_=st.invariants(q,False)
            if max(abs(z-H))<max(abs(res)):c=q;break
        else:break
    return c

def step(st,c,H,A0):
    info,price,rows,err,mr=st.spectrum(c,A0)
    geom=float(max(price));metric=info['metric']
    geometry_first=geom>.99880
    if geometry_first:
        obj0,load0=price,rows
        guard,gl=err,mr;limit=metric+.030
    else:
        obj0,load0=err,mr
        guard,gl=price,rows;limit=max(.99895,geom+.00002)
    ub=np.vstack((np.column_stack((load0,-np.ones(len(obj0)))),np.column_stack((gl,np.zeros(len(guard))))))
    eq=np.column_stack((info['J'][:2],np.zeros(2)))
    bounds=[(max(-.012,-.063-u),min(.012,.063-u)) for u in c[:5]]
    bounds.extend([(max(-.008,-.037-c[5]),min(.008,.037-c[5])),(0,2.)])
    ans=linprog([0.]*6+[1.],A_ub=ub,b_ub=np.r_[-obj0,limit-guard],A_eq=eq,b_eq=H-info['H'],bounds=bounds,method='highs')
    if not ans.success:return c,None
    for f in [1.,.5,.25,.125,.0625]:
        q=root(st,c+f*ans.x[:6],H);out=st.spectrum(q,A0,False)
        g=max(out['focal'],out['ball']);m=out['metric']
        if max(abs(out['H']-H))>1e-9:continue
        if geometry_first:
            ok=g<geom-1e-7 and m<limit+.00002
        else:
            ok=g<=limit+.00001 and m<metric-1e-6
        if ok:return q,[geometry_first,f,g,m]
    return c,None

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    prior=np.load(p/'true-affine-equal-area-and-two-moduli-control-knots.npz');old=prior['coeff']
    G=np.fromfile(p/'actual-single-quintic-common-metric-controls.bin','<f8').reshape(81,73,3)
    ts=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6]);assert len(ts)==69
    grids=[E.grid(81,91,.131),E.grid(101,111,.223),E.grid(47,55,.117)]
    coeff=[];rows=[];tests=[]
    for i,t in enumerate(ts):
        st=Physical(w,C,G,t,*grids);zero=np.zeros(6)
        if i==0:H,A0=st.invariants(zero,False)
        if i==len(ts)//2:
            u=np.array([.11,-.23,.13,.17,-.12,.48]);v,A,J=st.invariants(zero)
            for e in (1e-5,1e-6):
                vp,ap=st.invariants(e*u,False);vm,am=st.invariants(-e*u,False)
                tests.append(float(np.max(abs(np.r_[vp-vm,np.log(ap/am)]/(2*e)-J@u))))
            if min(tests)>1e-6:raise ArithmeticError(str(tests))
        if i:
            warm=np.r_[[np.interp(t,prior['times'],old[:,k]) for k in range(5)],0.]
            candidates=[root(st,q,H) for q in (coeff[-1],zero,warm)]
            def score(q):
                d=st.spectrum(q,A0,False)
                return (max(abs(d['H']-H))>1e-9,max(d['focal'],d['ball']),d['metric'])
            c=min(candidates,key=score);steps=[]
            for j in range(7):
                c,record=step(st,c,H,A0)
                if record is None:break
                steps.append(record)
        else:c=zero;steps=[]
        coeff.append(c);q=st.spectrum(c,A0,False)
        rows.append([float(t),q['metric'],q['focal'],q['ball'],*q['H'],q['s'],*np.linalg.svd(q['J'][:2],compute_uv=False),steps])
        np.savez_compressed(out/'parallel-affine-equal-area-and-periods.npz',times=ts[:i+1],coeff=coeff)
        if i%12==0:print('parallel-affine active geometry phase',i, rows[-1],flush=True)
    coeff=np.array(coeff);held=[];marks=None;grids=[E.grid(103,113,.298),E.grid(127,133,.283),E.grid(59,67,.223)]
    for t in np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2]):
        z=Physical(w,C,G,t,*grids);c=np.array([np.interp(t,ts,coeff[:,k]) for k in range(6)])
        if t==0:H1,A1=z.invariants(c,False)
        q=z.spectrum(c,A1,False)
        held.append([t,q['metric'],q['focal'],q['ball'],*q['H'],q['s']])
        if t==0:start=q['marks']
        if t==1:marks=[signed_witness(start,q['marks'],sig)['lower']/2.66478 for sig in (1,-1)]
    data=np.array(held);work=np.array([a[:9] for a in rows]);summary=dict(jacobian_fd=tests,work_peaks=work[:,1:4].max(0).tolist(),
        work_period_range=np.ptp(work[:,4:6],axis=0).tolist(),minimum_H_singular=float(work[:,8].min()),
        independent_peaks=data[:,1:4].max(0).tolist(),independent_period_range=np.ptp(data[:,4:6],axis=0).tolist(),
        signed_motion=marks,offset_range=coeff[:,5].tolist(),scale_range=[float(min(data[:,6])),float(max(data[:,6]))],
        work=rows,held=held)
    (out/'complete-offset-affine-physical-constraints.json').write_text(json.dumps(summary,indent=1))
    print('held parallel-affine physical metrics periods and geometry', {k:v for k,v in summary.items() if k not in ('work','held','offset_range')},'offset extrema', min(coeff[:,5]),max(coeff[:,5]),flush=True)
if __name__=='__main__':main()
