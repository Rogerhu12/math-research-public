"""Return the true area and total mean curvature before solving the periods.

Affine stretch makes the added round parallel an ellipsoidal Gauss
support. The Gauss map of the torus has degree zero, so this support
changes area affinely and preserves total mean curvature exactly.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm,expm_frechet
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from shoot_actual_periods_and_project_contact import Base,Bank,E
from constant_area_parallel_repair import report

class Moments:
    def __init__(self,st,Mref=None):
        self.st=st;n=st.n;T=st.T[:n];D=-st.D[:n]
        g=T@T.transpose(0,2,1)
        self.rho=np.sqrt(np.linalg.det(g))/n
        self.normal=-st.N[:n]
        self.S=D.transpose(0,2,1)@np.linalg.solve(g,T)
        self.S=(self.S+self.S.transpose(0,2,1))/2
        self.tr=np.trace(self.S,axis1=1,axis2=2)
        self.K=.5*(self.tr**2-np.einsum('nij,nji->n',self.S,self.S))
        self.Astar=st.area
        self.Mstar=self.rho@self.tr/2 if Mref is None else Mref
    def controls(self,p,der=False):
        P=np.tensordot(p,E,axes=1);L=expm(P);Li=np.linalg.inv(L);A=Li@Li.T
        u=self.normal@A
        g=(u*self.normal).sum(axis=1)
        alpha=np.sqrt(g);Q=np.einsum('nij,nj->ni',self.S,u)
        uu=(u*Q).sum(axis=1)
        M=.5*self.rho@(np.einsum('nij,ij->n',self.S,A)-uu/g)
        area=self.rho@alpha
        lin=(self.rho*self.tr)@alpha
        quad=(self.rho*self.K)@alpha
        if min(M,lin)<1.e-6:raise ArithmeticError('signed mean or area return denominator')
        gamma=self.Mstar/M
        d=(self.Astar/gamma**2-area)/lin
        actual=area+d*lin+d*d*quad
        meta=np.array([M,area,lin,quad,gamma,d,gamma*gamma*actual/self.Astar-1.])
        if not der:return np.r_[p,d],meta
        dlog=[];dd=[];dactual=[]
        for v in E:
            dL=expm_frechet(P,v,compute_expm=False)
            dA=-Li@dL@A-A@dL.T@Li.T
            du=self.normal@dA;dg=np.sum(du*self.normal,axis=1)
            da=dg/(2*alpha)
            dM=.5*self.rho@(np.einsum('nij,ij->n',self.S,dA)-2*np.sum(du*Q,axis=1)/g+uu*dg/g**2)
            av=self.rho@da;lv=(self.rho*self.tr)@da;kv=(self.rho*self.K)@da
            dx=(2*self.Astar/gamma**2*dM/M-av-d*lv)/lin
            dlog.append(-dM/M);dd.append(dx)
            dactual.append(av+d*lv+d*d*kv+(lin+2*d*quad)*dx)
        mat=np.vstack((np.eye(5),dd))
        return np.r_[p,d],meta,mat,np.array(dlog)+.5*np.array(dactual)/actual
    def value(self,p,der=False,geometry=True):
        v=self.controls(p,der)
        y,m=v[:2]
        # Pass the true M-normalizing scale to the existing physical kernel.
        # The topological d^2 term is retained in this numerical quadrature
        # for the derivative check and is zero in the continuous definition.
        gamma=m[4];offset=y[5]
        raw=m[1]+m[2]*offset+m[3]*offset**2
        self.st.area=gamma**2*raw
        try:ans=self.st.model(y,der,geometry)
        finally:self.st.area=self.Astar
        if not der:return ans
        mat,shift=v[2:]
        if not geometry:return ans[0],ans[1]@mat
        h,g,z,val,jac,tag,feet,scale=ans
        J=jac@mat
        sig=np.empty(len(tag));ii=np.where(tag==0)[0];sg=np.ones(len(ii));sg[:len(ii)//2]=-1.
        J[ii]+=2*(val[ii]+sg)[:,None]*shift
        J[tag!=0]-=val[tag!=0,None]*shift
        return h,g@mat,z,val,J,tag,feet,scale

def period_return(f,p,h):
    for _ in range(7):
        v,A=f.value(p,True,False);err=np.linalg.norm(v-h)
        if err<2.e-9:break
        d=-np.linalg.lstsq(A,v-h,rcond=1.e-10)[0]
        d*=min(1.,.048/max(1.e-14,np.linalg.norm(d)))
        for alpha in (1.,.5,.25,.125,.0625):
            c=p+alpha*d
            cc,_=f.controls(c)
            if np.linalg.norm(c)>.25 or abs(cc[5])>.17:continue
            if np.linalg.norm(f.value(c,False,False)[0]-h)<err:
                p=c;break
        else:break
    return p

def loss(z,h):
    return 3*np.linalg.norm(z[0]-h)+max(0.,z[2][1:].max()-.997)+.035*z[2][0]
def choose(f,p,h):
    count=0
    for _ in range(6):
        z=f.value(p,True);p0,A,val,J,tag=z[0],z[1],z[3],z[4],z[5]
        add=np.c_[-(tag!=0).astype(float),-(tag==0).astype(float)]
        sol=linprog(np.r_[np.zeros(5),1.,.035],A_ub=np.c_[J,add],b_ub=-val,A_eq=np.c_[A,np.zeros((2,2))],b_eq=h-p0,
                    bounds=[(-.027,.027)]*5+[(.997,None),(0,None)],method='highs')
        if not sol.success:break
        old=loss(z,h)
        for a in (1.,.5,.25,.125,.0625):
            c=period_return(f,p+a*sol.x[:5],h);u,_=f.controls(c)
            if abs(u[5])>.17 or np.linalg.norm(c)>.25:continue
            if loss(f.value(c),h)<old-1.e-6:p=c;count+=1;break
        else:break
    return p,count

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    old=PchipInterpolator(sh['times'],sh['controls'][:,:5],axis=0)
    extra=np.unique(sh['feet'][::6].reshape(-1,2),axis=0)
    bank=Bank(base,(29,37),.426,extra,float(a['common_scalar']),a['tensor'])
    m0=Moments(bank.at(0.));M=m0.Mstar
    h=m0.value(np.zeros(5),False,False)[0];ww=[];cs=[];cnt=[];ff=[];mom=[]
    for t in sh['times']:
        f=Moments(bank.at(t),M);u=old(t)
        seed=cs[-1] if cs else np.zeros(5)
        a0=period_return(f,u,h);b0=period_return(f,seed.copy(),h)
        x=min([a0,b0],key=lambda v:loss(f.value(v),h))
        if t<=1/16:x,n=np.zeros(5),0
        else:x,n=choose(f,x,h)
        x=np.rint(x*2**36)/2**36
        v=f.value(x);ff.extend(v[6]);cs.append(x);cnt.append(n);mom.append(f.controls(x)[1])
        ww.append([*v[0]-h,*v[2]])
    clk=PchipInterpolator(sh['times'],np.array(cs),axis=0)
    b=Bank(base,(47,59),.789,np.unique(np.vstack((extra,ff)),axis=0),float(a['common_scalar']),a['tensor'])
    M0=Moments(b.at(0.)).Mstar;h=Moments(b.at(0.),M0).value(np.zeros(5),False,False)[0]
    ht=np.unique(np.r_[sh['times'],(np.arange(149)+.451)/149,(sh['times'][:-1]+sh['times'][1:])/2])
    rows=[];mh=[];marks=[]
    for t in ht:
        f=Moments(b.at(t),M0);pr=clk(t);v=f.value(pr);m=f.controls(pr)[1]
        rows.append([*v[0]-h,*v[2]]);mh.append(m);marks.append(v[6])
    rows=np.array(rows);mh=np.array(mh)
    # Check the five analytic chain-rule columns at an actual nonzero phase.
    f=Moments(b.at(.537),M0);u=clk(.537);_,_,mat,_=f.controls(u,True);dh=[]
    for v in np.eye(5):
        dx=2.e-6;ph=f.controls(u+dx*v)[0];pl=f.controls(u-dx*v)[0]
        dh.append((ph[5]-pl[5])/(2*dx))
    rr=dict(nodes=len(cs),held=len(ht),sites=len(b.q),accepted=int(sum(cnt)),common_M_work=M,common_M_held=M0,
       independent_max=abs(rows).max(axis=0).tolist(),offset_range=mh[:,5].min().item(),
       offset_upper=mh[:,5].max().item(),scale=[mh[:,4].min(),mh[:,4].max()],
       integrated_area_relative_quadrature_remainder=abs(mh[:,6]).max(),
       minimum_denominators=np.min(mh[:,[0,2]],axis=0).tolist(),
       fd_max_offset_response=float(np.max(abs(np.array(dh)-mat[5]))))
    from directed_marked_terminal_shoot import mark_prices
    last=Moments(b.at(1.),M0)
    y,meta=last.controls(clk(1.))
    patch=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    nodes=patch['exact_material_labels']
    chord=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')['raw_chord_labels'].reshape(-1,2).tolist()
    rr['actual_terminal_marked_and_image_prices']=mark_prices(base,np.asarray(nodes+chord),len(nodes),patch['signed_measures'],y,
             expm(np.tensordot(y[:5],E,axes=1)),meta[4],.0114)
    print('simultaneous area and total mean curvature with a two-period return',rr,flush=True)
    np.savez_compressed(o/'complete_affine_parallel_torus_with_area_and_total_mean_curvature_fixed.npz',
                        times=sh['times'],P=cs,work=ww,work_moments=mom,steps=cnt,held=ht,price=rows,moments=mh,
                        feet=marks,initial_common_M=M0)
    report(o,'two_global_integrals_and_the_real_periods_of_the_same_moving_torus.json',rr)
if __name__=='__main__':main()
