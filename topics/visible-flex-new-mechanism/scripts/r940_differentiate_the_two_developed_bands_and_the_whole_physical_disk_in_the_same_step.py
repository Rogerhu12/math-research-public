"""Differentiate the true developed rim and the complete signed physical lid together."""
import numpy as np
import sys,time,hashlib,json
from pathlib import Path
from scipy import sparse as sp
from scipy.special import betaln
import r940_continue_the_complete_six_jet_cap_on_the_controlled_waist_with_two_exact_moments_and_the_pole_law as exact
import r940_continue_both_true_bands_with_the_inner_ball_debit_of_the_two_horizontal_moments as upstream
import r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers as core
from r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers import dot,mul,pairs,length
# Keep all row slots so trial derivatives of the changed entrance use
# precisely the same sites and hinges as the analytic Cartesian columns.
class FullRows(core.Grid):
    def eval(self,x,jac=False,detail=False):
        h,cx,cy=x[:3];L,J,dL,dJ,w=self.rho.values(x[:self.nu],self.M,self.y)
        J=J.repeat(len(self.a));dJ=dJ.repeat(len(self.a),axis=0)
        basis=np.r_[1,L,L*L,h,cx,cy]
        comb=np.zeros((6,self.nu));comb[1]=L*dL;comb[2]=2*L*L*dL;comb[3:,:3]=np.eye(3)
        jets=self.C@basis+self.fixed+self.layer.jets(self.ops,x[self.nu:])
        X,S,T,P,Q,Z=jets
        U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
        cr=np.cross(U,V);area=length(cr)
        if area.min()<1e-7:raise ValueError('singular')
        N=cr/area[:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
        b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
        r=self.cfg['R'];axis=np.array(self.cfg['axis'])
        rad=length(X);flow=dot(N*axis,X-r*N)
        outv=[];blocks=[]
        def add(value,deriv,idx=None,scale=1.,smooth=0.):
            if idx is None:idx=slice(None)
            if not smooth:g=value[idx]*scale
            else:
                idx=slice(None)
                v=value[idx]/smooth
                g=np.logaddexp(0.,v)*(smooth*scale)
                scale=scale/(1+np.exp(np.minimum(700.,-v)))
            if not len(g):return
            outv.append(g)
            if not jac:return
            # Partials w.r.t. X,U,V,A,B,C,N. Missing slots are identically zero.
            grad=deriv(idx)
            if 6 in grad:
                d=grad.pop(6);n=N[idx];q=(d-mul(dot(d,n),n))/area[idx,None]
                grad[1]=grad.get(1,0)+np.cross(V[idx],q)
                grad[2]=grad.get(2,0)+np.cross(q,U[idx])

            dd=np.zeros((len(g),6));col=[None]*3
            logL=np.zeros(len(g));logJ=logL.copy()
            for t,z in grad.items():
                a,b=pairs[t]
                zz=z/((L**a)*(J[idx,None]**b))
                df=dot(zz,jets[t,idx])
                logL-=a*df;logJ-=b*df
                dd+=np.einsum('ik,ikj->ij',zz,self.C[t,idx])
                for l in range(3):
                    tmp=self.ops[t][l][idx].multiply(zz[:,l,None]).tocsr()
                    col[l]=tmp if col[l] is None else col[l]+tmp
            dense=dd@comb+logL[:,None]*dL+logJ[:,None]*dJ[idx]
            tab=sp.hstack([sp.csr_matrix(dense),*col],format="csr")
            blocks.append(tab.multiply(scale[:,None]).tocsr() if smooth else tab*scale)

        add(E-1,lambda i:{1:2*U[i]})
        add(F,lambda i:{1:V[i],2:U[i]},scale=np.sqrt(2.))
        add(G-1,lambda i:{2:2*V[i]})
        focus,convex,flowweight,sizeweight=self.cfg['gate']
        add(flow-.03,lambda i:{0:N[i]*axis,6:(X[i]-2*r*N[i])*axis},None,flowweight,-.004)
        add(rad-self.cfg['radius_target'],lambda i:{0:X[i]/rad[i,None]},None,sizeweight,.002)

        slack=self.cfg['slack']
        for alpha,beta,margin,weight in [(1.,-r,slack,focus),(1.,r,slack,focus),(0.,r,0.,convex)]:
            # Require the actual generalized radii, not principal values in the unachieved target.
            a=alpha*E+beta*b0;d=alpha*G+beta*b2;b=alpha*F+beta*b1
            low=.5*(a+d-np.hypot(a-d,2*b))
            def mineig(i):
                th=.5*np.arctan2(2*b[i],a[i]-d[i]);p=-np.sin(th);q=np.cos(th)
                v=mul(p,U[i])+mul(q,V[i])
                t=-beta*N[i];pp=p*p;pq=2*p*q;qq=q*q
                return {1:mul(2*alpha*p,v),2:mul(2*alpha*q,v),
                        3:mul(pp,t),4:mul(pq,t),5:mul(qq,t),
                        6:-beta*(mul(pp,A[i])+mul(pq,B[i])+mul(qq,C[i]))}
            if weight:add(low-margin,mineig,None,weight,-self.cfg['soft_focus'])
        # Both extremal eigenvalues of G-I; the two signed hinge costs
        # are continuous through a repeated eigenvalue.
        cap=self.cfg['gram_cap'];wg=self.cfg['gram_weight']
        mag=np.hypot(E-G,2*F)
        for sign in (-1,1):
            val=.5*(sign*(E+G-2)+mag)
            def active(i):
                th=.5*np.arctan2(2*F[i],E[i]-G[i])
                p=np.cos(th);q=np.sin(th)
                if sign<0:p,q=-q,p
                direction=mul(p,U[i])+mul(q,V[i])
                return {1:mul(2*sign*p,direction),2:mul(2*sign*q,direction)}
            add(val-cap,active,None,wg,.004)
        yy=self.y[:,None]
        coeff=2*yy*np.exp((self.rho.a-1)*np.log(yy*yy)+(self.rho.b-1)*np.log1p(-yy*yy)-betaln(self.rho.a,self.rho.b))
        coeff=coeff.repeat(len(self.a),axis=0)
        dw=self.rho.dw
        K=coeff@w/(L*J)
        KK=(b0*b2-b1*b1)/D
        gw=r*r*self.cfg['gauss']
        def dgauss(i):
            return {1:-2*mul(K[i],mul(G[i],U[i])-mul(F[i],V[i])),
                    2:-2*mul(K[i],mul(E[i],V[i])-mul(F[i],U[i])),
                    3:-mul(b2[i],N[i]),4:mul(2*b1[i],N[i]),5:-mul(b0[i],N[i]),
                    6:-mul(b2[i],A[i])+mul(2*b1[i],B[i])-mul(b0[i],C[i])}
        add(b0*b2-b1*b1-K*D,dgauss,scale=gw)
        if jac:
            dK=np.pad((coeff@dw)/(L*J[:,None]),((0,0),(3,0)))-K[:,None]*(dL+dJ)
            correction=sp.csr_matrix((-gw*D[:,None])*dK)
            blocks[-1]+=sp.hstack([correction,sp.csr_matrix((len(J),len(x)-self.nu))],format='csr')
        # Match physical pole determinant against the true leading radial density.
        pole_actual=cx*cy/L**4
        pole_target=2*(self.rho.b[0])*w[0]/L**2
        zscale=self.cfg['pole_weight']*np.sqrt(len(J))*r*r
        outv.append(np.array([zscale*(pole_actual-pole_target)]))
        if jac:
            dp=np.r_[0.,cy/L**4,cx/L**4,-2*self.rho.b[0]*dw[0]/L**2]
            dp+=dL*(2*pole_target-4*pole_actual)
            blocks.append(sp.csr_matrix(np.r_[dp*zscale,np.zeros(len(x)-self.nu)][None,:]))
        f=np.hstack(outv)
        if jac:
            M=sp.vstack(blocks,format='csr');M.eliminate_zeros()
            return f,M
        if not detail:return f
        spec=.5*(abs(E+G-2)+np.hypot(E-G,2*F))
        mu=(G*b0-2*F*b1+E*b2)/(2*D)
        dev=np.sqrt(np.maximum(0.,mu*mu-(b0*b2-b1*b1)/D))
        def peak(v):
            i,j=np.unravel_index(v.argmax(),(len(self.y),len(self.a)))
            return [float(v.max()),float(self.y[i]),float(self.a[j])]
        return dict(min_target=float(K.min()),max_target=float(K.max()),gauss=peak(r*r*abs(KK-K)),pole_gap=float(r*r*(pole_actual-pole_target)),
            n=len(J),L=float(L),H=float(h),Cx=float(cx),Cy=float(cy),
            pole_focal=float(r*max(abs(cx),abs(cy))/L**2),
            spec=peak(spec),rms=float(np.mean(spec**2)**.5),
            cost=float(np.dot(f,f)/len(J)),area=float(area.min()),radius=float(rad.max()),
            mixed=float(abs(F).max()),flow=float(flow.min()),focal=peak(r*(abs(mu)+dev)),
            smallest=float(np.min(mu-dev)),weights=w.tolist())


def propagate(flow,u):
    if not (.048<u[0]<.169 and 1.05<u[1]<3.9 and .00005<u[-7]<.17 and
            min(u[-6:])>.0001 and max(u[-6:])<2.8):
        raise ValueError('outside band parameter box')
    try:diag,a=flow.terms(u,True)
    except ArithmeticError as err:raise ValueError(str(err))
    if not np.isfinite(diag['total']):raise ValueError('unstable wave')
    J,q=a['J'],a['Jp']
    k,m=a['field'].T
    X,E,V,N=np.split(a['spatial'],4,axis=1)
    rows=np.column_stack([k/J,m/J**2,X,E,V,-N])
    c,sym,xp=core.entry(rows)
    diag['angular_defect']=float(length(xp-J*E).max())
    diag['sym']=sym
    return c,J,q,diag,a

class Physical:
    def __init__(self,cfg,seed,layer,y,a,flow,u):
        self.layer=layer;self.flow=flow
        self.y=y;self.a=a;self.cfg=cfg
        self.u0=u.copy();self.nf=len(u);self.seed=seed
        c,J,q,_,_=propagate(flow,u)
        rho=exact.Constrained(J,q,cfg,seed)
        self.lid=exact.Coupled(cfg,rho,c,[layer],y,a)
        self.lid.grid.__class__=FullRows
        self.nu=len(u)+self.lid.nu
        self.norm=np.sqrt(len(y)*len(a))
        self.weight=np.r_[.075,.87,np.full(self.nf-9,.55),.08,np.full(6,1.)]
        self.cache=None
    def update(self,u):
        if self.cache is not None and np.array_equal(self.cache,u):return self.last
        c,J,q,diag,z=propagate(self.flow,u)
        d=self.lid;rho=exact.Constrained(J,q,self.cfg,self.seed)
        d.rho=rho;d.grid.rho=rho
        d.grid.C=core.lift(c,self.y,self.a)
        self.last=diag,z;self.cache=u.copy()
        return self.last
    def edge(self,u,diag):
        a=diag['waist']
        soft=lambda x:np.logaddexp(0.,x/.002)*.002
        f=np.array([diag['first_focal']-.968,diag['focus']-.968,
            10*(diag['first_radius']-1.461),10*(diag['peak_radius']-1.461),
            .018-diag['first_flow'],.018-diag['flow'],
            .295*a['max_k']-.969,.076-a['min_k'],.072-diag['min_k'],
            .0006-u[-7],u[-7]-.155,.056-u[0],u[0]-.158,
            .002-u[-6:].min(),u[-6:].max()-2.45])
        return self.norm*np.r_[1.6*soft(f),self.cfg['reg']*(u-self.u0)/self.weight]
    def eval(self,x,jac=False,detail=False):
        u=x[:self.nf];v=x[self.nf:];d=self.lid
        diag,_=self.update(u)
        if detail:
            out=d.eval(v,detail=True)
            out.update(front=diag['first_focal'],back=diag['focus'],
                 first_radius=diag['first_radius'],back_radius=diag['peak_radius'],
                 angular_defect=diag['angular_defect'])
            return out
        extra=self.edge(u,diag)
        if not jac:return np.r_[d.eval(v),extra]
        f,M=d.eval(v,jac=True)
        base=np.r_[f,extra]
        steps=3e-6*np.maximum(abs(u),self.weight*.5)
        A=np.empty((len(base),self.nf))
        for i,h in enumerate(steps):
            up=u.copy();up[i]+=h
            dn=u.copy();dn[i]-=h
            def step(w):
                diag,_=self.update(w)
                return np.r_[d.eval(v),self.edge(w,diag)]
            A[:,i]=(step(up)-step(dn))/(2*h)
        self.update(u)
        B=sp.vstack([M,sp.csr_matrix((len(extra),len(v)))],format='csr')
        return base,sp.hstack([sp.csr_matrix(A),B],format='csr')
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    for r in [cfg,cfg['seed']]:assert hashlib.sha256(Path(r['input']).read_bytes()).hexdigest()==r['sha']
    upstream.tail.compile_wave();upstream.front.compile_wave()
    u=np.load(cfg['input'],allow_pickle=False)['all_controls']
    t=np.load(cfg['seed']['input'],allow_pickle=False)
    seed=dict(level2=t['level0'],weights=t['weights'])
    nr,na=cfg["new_grid"];b=core.SavedLayer((t["radial0"],t["angular0"]),nr,na)
    nold=cfg['order']+2
    b.coef=t["level0"][nold:]
    assert len(b.coef)==sum(b.sizes)
    x=np.r_[u,t["level0"]]
    reports=[]
    for level,d in enumerate(cfg["schedule"]):
        cfg.update(d)
        flow=upstream.WaistControl(cfg,cfg['angles'])
        offsets=[.26,.75] if level==0 else [.163,.489,.841]
        y=np.unique(np.r_[b.r[1:-1],core.samples(b.r,offsets,False),.9997,.99264])
        a=np.unique(np.r_[b.a,core.samples(b.a,offsets,True),.1077964,.5467900])
        obj=Physical(cfg,seed,b,y,a,flow,u)
        core.out(start=obj.eval(x,detail=True))
        x,hist=core.solve(obj,x,cfg['iterations'],cfg['eta'])
        train=obj.eval(x,detail=True)
        nu=obj.nu;del obj
        changed=x[:len(u)]
        b.coef=x[nu:]
        test_flow=upstream.WaistControl(cfg,4096)
        c,J,q,angle,packet=propagate(test_flow,changed)
        rho=exact.Constrained(J,q,cfg,seed)
        z=[.001,.054,.298,.611,.779,.944,.999]
        yt=np.unique(np.r_[b.r[1:-1],core.samples(b.r,z,False)])
        at=np.unique(np.r_[b.a,core.samples(b.a,z,True)])
        checks=[]
        for ys in np.array_split(yt,6):
            test=exact.Coupled(cfg,rho,c,[b],ys,at)
            checks.append(test.eval(x[len(u):],detail=True));del test
        independent={}
        for name in checks[0]:
            vs=[d0[name] for d0 in checks]
            if name=="n":v=sum(vs)
            elif name in ('min_target','edge','area','flow','smallest'):v=min(vs)
            else:v=max(vs)
            independent[name]=v
        result=dict(level=level,steps=len(hist),train=train,independent=independent,angle=angle)
        core.out(**result);reports.append(result)
        path=dest/f'joint-physical-disk-{level}.npz'
        np.savez_compressed(path,**packet,radial0=b.r,angular0=b.a,level0=x[len(u):],weights=independent['weights'],history=np.array(hist))
        print('JOINT_CAP_ARRAY',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
        (dest/'physical-tests.json').write_text(json.dumps(reports,indent=2))
if __name__=='__main__':main()
