"""Balance both physical torus moduli with global world affinities; test the full tensor, area-normalized curvature and chords."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import geometry as E
from harm_world import Periods
from joint_all import signed_witness

def sym(a,b):
    M=np.zeros((3,3));M[a,b]=M[b,a]=1.;return M
D=np.stack([sym(0,0)-sym(2,2),sym(1,1)-sym(2,2),sym(0,1),sym(0,2),sym(1,2)])
def matrix(c):return np.eye(3)+np.einsum('k,kij->ij',c,D)
def quad(x):
    return np.einsum('pi,kij,pj->pk',x,D,x,optimize=True)
radius=.266478
def baseworld(w,C,t,g):
    h=E.hats(t)@C
    return w.at_grid(t,g)+g.small.jets(h[:240].reshape(8,10,3))
class Station:
    def __init__(self,w,C,static,t,ig,mg,geo):
        registered=E.Registered(w,t,E.hats(t)@C,mg);self.m=registered.Ty;self.material_positions=registered.Y
        g=E.Basis(mg.y,81,73,0).jets(static)[:,0]
        self.R=np.linalg.inv(np.linalg.cholesky(g[:,[0,1,1,2]].reshape(-1,2,2)))
        self.T=baseworld(w,C,t,ig)[:,1:3].reshape(*ig.shape,2,3)
        W=baseworld(w,C,t,geo)
        self.X=W[:,0];self.Tg=W[:,1:3];N=np.cross(W[:,1],W[:,2]);self.N=N/np.linalg.norm(N,axis=1)[:,None]
        self.II=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),self.N)
    def invariants(self,c,loads=True):
        P=matrix(c);L=np.linalg.cholesky(P);u=Periods(self.T@L);H=u.H;J=np.sqrt(np.linalg.det(H));A=u.density.mean()
        vals=np.array([np.log(H[0,0]/J),H[0,1]/J])
        if not loads:return vals,A
        inv=u.inverse;rho=u.density
        dH=(np.array([[1/H[0,0],0],[0,0]])-.5*np.linalg.inv(H),np.array([[0.,.5],[.5,0.]])/J-.5*vals[1]*np.linalg.inv(H))
        jac=[]
        for d in (*dH,None):
            if d is None:stress=.5*rho[...,None,None]*inv/A
            else:
                z=u.D@d@u.D.swapaxes(-1,-2)
                stress=.5*rho[...,None,None]*np.einsum('...ij,...ij->...',z,inv)[...,None,None]*inv-rho[...,None,None]*(inv@z@inv)
            world=np.einsum('pqai,pqab,pqbj->ij',self.T,stress,self.T,optimize=True)/rho.size
            jac.append(np.einsum('ij,kij->k',world,D))
        return vals,A,np.asarray(jac)
    def shape(self,c,A0):
        val,A,J=self.invariants(c,True);s=np.sqrt(A0/A)
        P=matrix(c);Pi=np.linalg.inv(P);L=np.linalg.cholesky(P)
        world=self.X@L*s;normal=self.N@np.linalg.inv(L.T)
        den=np.linalg.norm(normal,axis=1);normal=normal/den[:,None]
        ev,V=np.linalg.eigh(self.R@(s*s*self.m@P@self.m.swapaxes(-1,-2))@self.R.swapaxes(-1,-2))
        ii,kk=np.unravel_index(np.argsort(abs(ev-1).ravel())[-70:],ev.shape)
        a=np.einsum('pji,pj->pi',self.R[ii],V[ii,:,kk]);v=np.einsum('pi,pij->pj',a,self.m[ii]);vPv=np.einsum('pi,ij,pj->p',v,P,v)
        # Gradient of the ordinary relative eigenvalue, with log-area differentiation in s^2.
        lm=ev[ii,kk];rows=np.sign(lm-1)[:,None]*lm[:,None]*(quad(v)/vPv[:,None]-J[2])
        target=np.abs(lm-1);raw=self.Tg;G=raw@P@raw.swapaxes(-1,-2);Q=np.linalg.inv(np.linalg.cholesky(G))
        cv,d=np.linalg.eigh(Q@self.II@Q.swapaxes(-1,-2));j=np.argmax(abs(cv),axis=1);i=np.arange(len(j))
        k0=abs(cv[i,j])*radius/(s*den)
        dirs=np.einsum('pji,pj->pi',Q,d[i,:,j]);tau=np.einsum('pi,pij->pj',dirs,raw)
        def geomrow(idx,vec):
            N=self.N[idx];v=N@Pi
            return .5*J[2]+.5*quad(v)/np.einsum('pi,pi->p',N,v)[:,None]-quad(vec)/np.einsum('pi,ij,pj->p',vec,P,vec)[:,None]
        ix=np.argsort(k0)[-30:];gloads=[k0[ix,None]*geomrow(ix,tau[ix])];prices=[k0[ix]]
        Aidx=[];Bidx=[];tree=cKDTree(world)
        for sign in (-1,1):
            _,ids=tree.query(world+sign*radius*normal,k=6);a=np.repeat(i,6);b=ids.ravel();ok=a!=b
            Aidx.append(a[ok]);Bidx.append(b[ok])
        aa=np.concatenate(Aidx);bb=np.concatenate(Bidx);ch=self.X[aa]-self.X[bb]
        p2=np.einsum('pi,ij,pj->p',ch,P,ch);charge=(2*radius/s)*abs(np.einsum('pi,pi->p',ch,self.N[aa]))/(den[aa]*p2)
        ix=np.argsort(charge)[-45:];gloads.append(charge[ix,None]*geomrow(aa[ix],ch[ix]));prices.append(charge[ix])
        return dict(H=val,area=A,s=s,J=J,lam=float(target.max()),matrix=P,
                    signed_geometry=[float(k0.max()),float(charge.max())]),rows,target,np.vstack(gloads),np.concatenate(prices)

def balance(S,c,H0):
    c=c.copy();rank=None
    for k in range(9):
        h,a,j=S.invariants(c);r=h-H0
        rank=np.linalg.svd(j[:2],compute_uv=False)
        if abs(r).max()<3e-12:return c,float(rank[-1])
        v=-np.linalg.lstsq(j[:2],r,rcond=1e-9)[0];accepted=False
        for step in (1.,.5,.25,.125):
            u=c+step*v
            if np.linalg.eigvalsh(matrix(u)).min()<.90:continue
            h1,_=S.invariants(u,False)
            if abs(h1-H0).max()<abs(r).max():c=u;accepted=True;break
        if not accepted:break
    return c,float(rank[-1])
def run():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    g=np.fromfile(p/'actual-single-quintic-common-metric-controls.bin','<f8').reshape(81,73,3)
    grids=(E.grid(55,63,.133),E.grid(43,47,.293),E.grid(73,81,.223))
    t=np.linspace(0,1,17);rows=[];phase=[];c0=np.zeros(5);hes=[];tests=[];h0=A0=None
    for j,tt in enumerate(t):
        station=Station(w,C,g,tt,*grids)
        if j==0:h0,A0=station.invariants(c0,False)
        if j==8:
            u=np.array([.18,-.21,.27,.34,-.22]);v,a,J=station.invariants(c0)
            for step in (3.e-5,3.e-6):
                h1,area1=station.invariants(step*u,False);hm,aream=station.invariants(-step*u,False)
                fd=np.r_[h1-hm,np.log(area1/aream)]/(2*step)
                tests.append(float(np.max(abs(fd-J@u))))
            if min(tests)>1e-6:raise ArithmeticError('physical affine period and area gradients '+str(tests))
        base=station.shape(c0,A0)[0]
        c,sigma=balance(station,c0,h0);record=[]
        if j:
            for it in range(3):
                info,load,target,gr,gval=station.shape(c,A0)
                B=np.column_stack([load,-np.ones(len(load))])
                A=np.vstack([B,np.column_stack([gr,np.zeros(len(gr))])])
                hi=np.r_[-target,np.maximum(.9985,gval-.0013)-gval]
                eq=np.column_stack([info['J'][:2],np.zeros(2)])
                bounds=[(max(-.012,-.03-v),min(.012,.03-v)) for v in c]+[(0.,1.5)]
                ans=linprog([0.,0.,0.,0.,0.,1.],A_ub=A,b_ub=hi,A_eq=eq,b_eq=[0,0],bounds=bounds,method='highs')
                if not ans.success:break
                moved=False
                for step in (1.,.5,.25,.125,.0625):
                    u,sg=balance(station,c+step*ans.x[:5],h0)
                    q=station.shape(u,A0)[0]
                    if q['lam']>=info['lam']-1e-7:continue
                    if max(q['signed_geometry'])>max(.9990,max(info['signed_geometry'])-.00005*step):continue
                    if max(abs(q['H']-h0))>1e-9:continue
                    c=u;record.append([it,step,q['lam'],q['signed_geometry']]);moved=True;break
                if not moved:break
        u=station.shape(c,A0)[0]
        phase.append(c);hes.append(sigma);rows.append(dict(t=float(tt),baseline=base['lam'],lam=u['lam'],
                 price=u['signed_geometry'],scaled_by=u['s'],period_residual=(u['H']-h0).tolist(),sv=sigma,steps=record))
    phase=np.array(phase);np.savez_compressed(o/'true-affine-equal-area-and-two-moduli-control-knots.npz',times=t,coeff=phase)
    hg=(E.grid(89,101,.287),E.grid(57,65,.137),E.grid(101,111,.283));held=[];n=65
    for j,tt in enumerate(np.linspace(0,1,n)):
        st=Station(w,C,g,tt,*hg);u=tt*(len(phase)-1);k=min(int(u),len(phase)-2)
        c=phase[k]*(k+1-u)+phase[k+1]*(u-k)
        if j==0:h1,A1=st.invariants(c0,False);start=st.material_positions.copy()
        q=st.shape(c,A1)[0];h=q['H']
        held.append([tt,q['lam'],*q['signed_geometry'],*h,q['s'],*np.linalg.eigvalsh(q['matrix'])[[0,-1]]])
    end=q['s']*st.material_positions@np.linalg.cholesky(q['matrix'])
    marks=[signed_witness(start,end,sg)['lower']/2.66478 for sg in (1,-1)]
    data=np.array(held);summary=dict(knots=rows,affine_three_row_fd=tests,held_signed_motion=marks,
         held_terminal_diameter_lower=q['s']*np.sqrt(np.linalg.eigvalsh(q['matrix']).min())*2.8051089082,harmonic_rows_min_sigma=float(min(hes)),
         work_periods_max=float(np.max(abs(np.array([r['period_residual'] for r in rows])))),
         independent_peak=float(data[:,1].max()),independent_maximum_focal_or_ball=np.max(data[:,2:4],axis=0).tolist(),
         independent_physical_period_ranges=np.ptp(data[:,4:6],axis=0).tolist(),extreme_scales=[float(data[:,6].min()),float(data[:,6].max())],held=held)
    (o/'complete-affine-calibration-of-world-periods-area-and-material-tensor.json').write_text(json.dumps(summary,indent=1))
    print('true global world affinity and two modulus response', {k:v for k,v in summary.items() if k not in ('knots','held')},'accepted per phase',[len(v['steps']) for v in rows],flush=True)
if __name__=='__main__':run()
