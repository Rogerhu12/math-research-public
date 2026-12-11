"""Continue a saved three-integral movie by changing its physical shapes and positive material maps."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat
from scipy.spatial.transform import Rotation
import r940_jointly_adjust_the_equal_moment_nonconvex_analytic_spheres_and_their_complete_positive_material_flow as joint
from r940_change_the_gauss_mass_of_the_actual_equal_moment_spheres_and_release_the_mark_trajectories import field,price,boost,measures
from r940_measure_the_balanced_signed_parallel_of_the_same_three_analytic_spheres import diameter

def fit_mass(c,donor,tab,wt,target):
    c=c.copy();z=field(tab,c);v=field(tab,donor);b=0.
    for _ in range(12):
        mass,der=price(z,v,wt,b)
        if not np.isfinite(mass) or abs(der)<.05:raise ValueError('mass has no local transversal')
        if abs(mass-target)<3e-11:return c+b*donor,b
        b-=np.clip((mass-target)/der,-.03,.03)
    raise ValueError('positive mass correction failed')

class Section(joint.Section):
    """Only the derivative tangential to the physical mass level is returned."""
    def __init__(self,m,c,delta,tab,wt,donor,reference=None):
        self.m=m;self.c=c;self.k=len(c);u,g,A=field(tab,c);du,dg,dA=tab
        w=np.sqrt(u*u+(g*g).sum(1));B=u[:,None,None]**2*np.eye(2)+g[:,:,None]*g[:,None,:]
        bi=np.linalg.inv(B);bb=bi@A@bi
        area=wt@(w/u**3);mean=.5*wt@np.einsum('nij,nji->n',bi,A);excess=mean**2-4*np.pi*area
        if excess<=0 or min(u)<=0:raise ValueError('parallel and radius guard')
        self.reference=[mean,excess] if reference is None else reference
        self.s=np.sqrt(self.reference[1]/excess);self.d=delta+(self.reference[0]-self.s*mean)/(4*np.pi)
        det=A[:,0,0]*A[:,1,1]-A[:,0,1]**2;co=A.copy();co[:,0,0]=A[:,1,1];co[:,1,1]=A[:,0,0];co[:,0,1]*=-1;co[:,1,0]*=-1
        dw=(u[:,None]*du+np.einsum('ni,nki->nk',g,dg))/w[:,None]
        self.positive=wt@(u*np.maximum(det,0)/w**3)
        self.dp=(wt*(det>0))@((du*det[:,None]+u[:,None]*np.einsum('nij,nkij->nk',co,dA))/w[:,None]**3-3*(u*det/w**4)[:,None]*dw)
        ref=float(self.dp@donor)
        if abs(ref)<.05:raise ValueError('mass derivative')
        self.tangent=np.eye(self.k)[:,1:]-donor[:,None]*self.dp[None,1:]/ref
        da=(wt/u**3)@dw-(wt*3*w/u**4)@du
        dm=.5*wt@(np.einsum('nij,nkji->nk',bi,dA)-2*(u*np.trace(bb,axis1=1,axis2=2))[:,None]*du-2*np.einsum('ni,nki->nk',np.einsum('nij,nj->ni',bb,g),dg))
        self.ds=-self.s*(2*mean*dm-4*np.pi*da)/(2*excess);self.dd=-(mean*self.ds+self.s*dm)/(4*np.pi)
    def metric(self,n,der=False):
        out=super().metric(n,der)
        if not der:return out
        H,X,DX,J,P=out
        return H,X,DX,np.einsum('nkab,kj->njab',J,self.tangent),np.einsum('nka,kj->nja',P,self.tangent)

def marked(a,b,weights):
    mag=[];loads=[]
    for sg,w in zip((1,-1),weights):
        w=np.asarray(w);w=w/w.sum();x=a-w@a;y=b-w@b
        u,s,v=np.linalg.svd((x*w[:,None]).T@y)
        o=u@np.diag([1,1,sg*np.linalg.det(u@v)])@v
        res=y-x@o;v=np.sqrt(w@np.sum(res**2,axis=1));mag.append(v);loads.append(w[:,None]*res/v)
    return np.array(mag),loads

def base_map(parent,n,t):
    R=Rotation.from_rotvec(t*Rotation.from_matrix(parent['rotation']).as_rotvec()).as_matrix()
    p,J=boost(n,joint.local_frame(n),parent['axis'],t*float(parent['boost']));return p@R.T,R@J

def correct_section(cfg,m,parent,i,tab,wt,base,n,centers,guard,d0,output):
    v=parent['donor'];delta=float(parent['delta']);target=float(parent['target']);t=float(parent['phase'][i])
    def sec(c):
        cc,_=fit_mass(c,v,tab,wt,target)
        return Section(m,cc,delta,tab,wt,v,base.reference)
    cur=sec(parent['coeff'][i]);starts=cur.c.copy();p,J=base_map(parent,n,t)
    g0,x0,_=base.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));ww,_=measures(x0,cur.metric(p)[1],cfg['weight_iterations'])
    end=i==len(parent['phase'])-1
    # A maximizing signed measure may have several minimizing rigid maps. A small uniform part selects a differentiable physical witness.
    ww=[((1-cfg['witness_regularization'])*w+cfg['witness_regularization']/len(w)) if end else np.ones(len(w))/len(w) for w in ww]
    states=[];hist=[];k=len(v)-1;nc=k+2*len(centers)
    def diagnostics(ss,p,J,der):return joint.evaluate(ss,p,J,L,x0,ww,centers,der)
    rr=diagnostics(cur,p,J,False);threshold=.3*d0+cfg['mark_slack'] if end else 0.
    if end and min(rr['mag'])<=threshold:raise ValueError(('actual initial signed witnesses',rr['mag'],threshold))
    initial=[*rr['eig'],rr['peak'],*rr['mag']]
    for it in range(cfg['steps']):
        rr=diagnostics(cur,p,J,True)
        def trial(d,alpha):
            c=cur.c.copy();c[1:]+=alpha*d[:k]
            ss=sec(c);pp,jj=joint.compose(p,J,centers,alpha*d[k:]);return ss,pp,jj
        if it==0:
            rng=np.random.default_rng(31217+i);dr=rng.normal(size=nc);dr[:k]*=.1;dr/=np.linalg.norm(dr)
            tmp=[]
            for sign in (-1,1):
                s1,p1,j1=trial(dr,sign*3e-6);a=diagnostics(s1,p1,j1,True)
                tmp.append(np.r_[a['res'][:2*len(n)],a['mag']])
            pred=np.r_[rr['J'][:2*len(n)]@dr,rr['mJ']@dr]
            gap=np.abs(rr['res'][:len(n)]-rr['res'][len(n):2*len(n)])>1e-3
            errors=np.abs((tmp[1]-tmp[0])/(6e-6)-pred)
            ge=errors[:2*len(n)][np.r_[gap,gap]].max();me=errors[-2:].max();err=max(ge,me)
            print('CONSTRAINED PHYSICAL AND MAP DERIVATIVE',i,'metric',ge,'two marks',errors[-2:].tolist(),flush=True)
            # Independent component comparison exposes the source of any failure at this actual field.
            tm,_,_=trial(dr,-3e-6);tp,_,_=trial(dr,3e-6);dc=cur.tangent@dr[:k]
            print('IMPLICIT TANGENTS',i,'shape',float(np.max(abs((tp.c-tm.c)/6e-6-dc))),'scale',float((tp.s-tm.s)/6e-6-cur.ds@dc),'offset',float((tp.d-tm.d)/6e-6-cur.dd@dc),flush=True)
            if err>8e-4:raise ValueError('unverified total derivative')
        mat=csr_matrix(rr['J']);N=len(rr['res']);mark=csr_matrix(rr['mJ'])
        # The objective is the actual largest absolute logarithmic generalized eigenvalue.
        A=bmat([[mat,-mat,-np.ones((N,1))],[-mat,mat,-np.ones((N,1))],[-mark,mark,np.zeros((2,1))],
                [csr_matrix(np.ones((1,nc))),csr_matrix(np.ones((1,nc))),np.zeros((1,1))]],format='csr')
        b=np.r_[-rr['res'],rr['res'],rr['mag']-threshold,cfg['trust']]
        lim=[(0.,cfg['physical_step'])]*k+[(0.,cfg['map_step'])]*(nc-k)
        sol=linprog(np.r_[np.full(2*nc,.001),1.],A_ub=A,b_ub=b,bounds=lim+lim+[(0,None)],method='highs')
        if not sol.success:break
        d=sol.x[:nc]-sol.x[nc:2*nc];accepted=False
        for a in 2.**(-np.arange(12)):
            try:ss,pp,jj=trial(d,a)
            except ValueError:continue
            radius=joint.rguard(m,ss.c,guard,ss)
            if radius<.1*d0+cfg['tube_slack']:continue
            cand=diagnostics(ss,pp,jj,False)
            if min(cand['mag'])<threshold or cand['peak']>=rr['peak']-2e-6:continue
            cur,p,J=ss,pp,jj;states.append(a*d[k:]);accepted=True
            hist.append([a,*cand['eig'],*cand['mag'],radius,cur.positive-target]);break
        if not accepted:break
    final=diagnostics(cur,p,J,False)
    print('CHANGED THREE INTEGRAL SECTION',json.dumps(dict(index=i,start=initial,accepted=len(hist),final=final['eig'],signed=final['mag'].tolist(),
        radius=joint.rguard(m,cur.c,guard,cur),physical_change=float(np.linalg.norm(cur.c-starts)))),flush=True)
    np.savez_compressed(output/f'changed-three-integral-section-{i}.npz',coeff=cur.c,steps=np.array(states),history=np.array(hist),weights=ww,centers=centers)
    return cur.c-starts,states

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    source=np.load(next(root.rglob('actual-three-integral-released-mark-sphere-0.npz')));data=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')))
    m=joint.Model(6);m.centers=list(np.split(data['axes'],np.cumsum([2*i+1 for i in range(6)])));v=source['donor']
    delta=float(source['delta']);target=float(source['target']);centers=joint.sphere(cfg['map_level'])[0]
    joint.measures=marked
    def setup(q):
        ang,w=joint.quad(q);tab=m.tab(ang);c,_=fit_mass(source['coeff'][0],v,tab,w,target);base=Section(m,c,delta,tab,w,v)
        D=base.s*diameter(m,c,ang)[0]+2*base.d;return w,tab,base,D
    wt,tab,base,d0=setup(cfg['quadrature']);n=joint.sphere(cfg['work_level'])[0];guard=joint.sphere(cfg['guard_level'])[0]
    mid,end=[correct_section(cfg,m,source,i,tab,wt,base,n,centers,guard,d0,out) for i in (8,16)]
    wt,tab,base,d0=setup(cfg['fine']);n=joint.sphere(cfg['independent_level'])[0];g0,x0,_=base.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0))
    rows=[];coeffs=[]
    for i,t in enumerate(source['phase']):
        a=min(2*t,2-2*t);b=max(0,2*t-1);c,_=fit_mass(source['coeff'][i]+a*mid[0]+b*end[0],v,tab,wt,target)
        ss=Section(m,c,delta,tab,wt,v,base.reference);p,J=base_map(source,n,t)
        p,J=joint.fixed_layers(p,J,centers,mid[1],a);p,J=joint.fixed_layers(p,J,centers,end[1],b)
        H,X,_=ss.metric(p);col=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1)
        lam=np.linalg.eigvalsh(joint.gram(col,H@col));rad=joint.rguard(m,c,n,ss);rows.append([t,lam.min(),lam.max(),rad,ss.s,ss.d,ss.positive-target]);coeffs.append(c)
    marks,mag=measures(x0,X,cfg['weight_iterations']*2);Dend=ss.s*diameter(m,c,n)[0]+2*ss.d;ans=np.array(rows)
    print('FULL REGISTERED THREE INTEGRAL MOVIE',json.dumps(dict(D0=d0,Dend=Dend,gap=Dend-d0,required=.3*d0,signed=mag.tolist(),count=len(n),
        eigen=[ans[:,1].min(),ans[:,2].max()],rmin=ans[:,3].min(),mass_error=np.max(abs(ans[:,-1])))),flush=True)
    np.savez_compressed(out/'changed-complete-registered-three-integral-movie.npz',coeff=coeffs,record=ans,centers=centers,
        mid=np.array(mid[1]),end=np.array(end[1]),weights=marks,material=n,rotation=source['rotation'],axis=source['axis'],
        boost=source['boost'],target=target,donor=v,delta=delta)
if __name__=='__main__':main()
