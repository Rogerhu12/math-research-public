"""Joint normal and two material velocities, fixed endpoint witnesses, three integral returns and the full common SPD dual."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog
from covector_rows import Fourier,geometric_rows,gram_direct,hodge_rows
from covector_world import World,material,array,structure,product,IJ
from covector_rows import frame
from class_reserve import interp
from density_mob import Family
from fixed_mark_charts import Anchors,ChartCertificate,clock,basis_fields,increment,ray_rows,gram
from common_projectors import Chords
from complete_primal import price_all
from anchored_common import max_abs_ends
from return_jets import Retract,PeriodAreaReturn,invariants
from shared_covector import prices,signed
import covector_cone as old

def addrow(A,t,nt,k,slot):
    out=np.zeros((len(A),nt*3*k))
    for i,w in clock(t,nt):out[:,(i*3+slot)*k:(i*3+slot+1)*k]+=w*A
    return csr_matrix(out)
def components(C,t):
    return sum(w*C[j] for j,w in clock(t,len(C)))
def raw_normal(w,z,b,coef):
    W=w.jets(z);f={i:a@coef[:,None] for i,a in b.jets(z).items()}
    return array(W),array(product(frame(W)[2],f))
def registered(z,t,layers,b,ac):
    J=np.tile(np.eye(2),(len(z),1,1));zz=z
    for s,C in layers:zz,J=increment(zz,J,t,C,b,ac,float(s))
    return zz,J

class Site:
    def __init__(self,w,z,J,b,ac,anchor):
        self.w=w;self.z=z;self.J=J;W=w.jets(z,False);self.T=np.stack([W[1,0],W[0,1]],1)
        self.H=np.stack([2*W[2,0],W[1,1],W[1,1],2*W[0,2]],1).reshape(-1,2,2,3)
        N=np.cross(self.T[:,0],self.T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        self.B=np.einsum('pabi,pi->pab',self.H,N);self.F,self.D=basis_fields(z,b)
        self.Fa,self.Da=basis_fields(z,b,ac) if anchor else (self.F,self.D)
        U=J.swapaxes(-1,-2)@self.T;self.G=U@U.swapaxes(-1,-2)
    def delta(self,t,C):
        v=0.;dv=0.;f=0.
        for j,a in clock(t,len(C)):
            F,D=(self.Fa,self.Da) if j in (0,len(C)-1) else (self.F,self.D)
            v+=a*(F@C[j,:2].T);dv+=a*np.einsum('pak,bk->pab',D,C[j,:2]);f+=a*self.F@C[j,2]
        du=np.einsum('pabi,pb->pai',self.H,v)+dv@self.T
        d=du@self.T.swapaxes(-1,-2)
        return self.J.swapaxes(-1,-2)@(d+d.swapaxes(-1,-2)-2*f[:,None,None]*self.B)@self.J
    def ray(self,ids,v,t,nt,k):
        e=np.einsum('pab,pb->pa',self.J[ids],v)
        u=np.einsum('pa,pai->pi',e,self.T[ids]);h=np.einsum('pa,pabi,pi->pb',e,self.H[ids],u)
        g=np.einsum('pi,pbi->pb',u,self.T[ids]);b=-2*np.einsum('pa,pab,pb->p',e,self.B[ids],e)
        out=np.zeros((len(ids),nt*3*k))
        for j,a in clock(t,nt):
            F,D=(self.Fa,self.Da) if j in (0,nt-1) else (self.F,self.D)
            f=F[ids];d=np.einsum('pa,pak->pk',e,D[ids])
            q=np.c_[(2*(h[:,:,None]*f[:,None,:]+g[:,:,None]*d[:,None,:])).reshape(len(ids),2*k),b[:,None]*self.F[ids]]
            out[:,3*k*j:3*k*(j+1)]=a*q
        return out

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(prev)
    bas=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');cap=float(bas['diameter_cap'])
    lab=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    arc=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    layers=list(zip(arc['steps'],arc['coefficients']));ac=Anchors(arc['anchors']);b=Fourier(4);k=b.size
    assert np.array_equal(arc['modes'],b.wave) and ac.rq.numerator==1
    cert=ChartCertificate(ac,b);cache={};ref=[None,None]
    def world(t):
        if float(t) not in cache:
            w=World(fam,t,interp(t,bas['times'],bas['coeff']),*ref);cache[float(t)]=w
            if ref[0] is None:ref[:]=[w.ref_H,w.ref_area]
        return cache[float(t)]
    nt=13;times=np.unique(np.r_[np.linspace(0,1,25),(np.arange(21)+.31)/21]);z=np.vstack([material((41,47),.35),ac.extra_points(.347,7)])
    sh=(53,63);zp=material(sh,.273);zg=material((101,109),.387);sites=[];E=[];geom=[];rh=[]
    for t in times:
        w=world(t);zz,J=registered(z,t,layers,b,ac)
        sites.append(Site(w,zz,J,b,ac,any(j in (0,nt-1) for j,v in clock(t,nt))))
        W=w.jets(zp,False);G,JG=gram_direct(W,b,zp);_,o=invariants(array(W),sh)
        E.append(addrow(hodge_rows(o,JG[:,:,:,-k:]),t,nt,k,2))
        val,M=geometric_rows(w,zg,b,cap,-1 if t==0 else 1 if t==1 else 0)
        geom.append(addrow(M[:,-k:],t,nt,k,2));rh.extend(np.maximum(0.,-val))
    mr,ma=old.marked_rows(world(0.),world(1.),rec,lab,b,cap,np.linspace(0,1,nt));m=ma.toarray()
    for j in [0,nt-1]:
        if j==0:A=addrow(m[:,(j+2)*k:(j+3)*k],0.,nt,k,2)
        else:A=A+addrow(m[:,(j+2)*k:(j+3)*k],1.,nt,k,2)
    geom.append(A);rh.extend(-mr)
    pe,_=basis_fields(ac.z,b)
    for j in [0,nt-1]:
        for name in (0,1):
            Q=addrow(np.vstack([pe,-pe]),j/(nt-1),nt,k,name);geom.append(Q);rh.extend(np.full(Q.shape[0],.0025*ac.r))
    I=vstack(E,format='csr');G=np.array([s.G for s in sites]);wh=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
    m=14;ch=Chords(m);a=np.pi/(2*m);rot=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    gauges=[wh,rot@wh];x=np.zeros((nt,3,k));R=max(ch.evaluate(G,Q)[0].max() for Q in gauges)
    rhs=[np.array(rh)];M=vstack(geom,format='csr');rows=[hstack([M,csr_matrix((M.shape[0],1))])]
    orig=R;best=x.copy();bestval=R;history=[]
    for it in range(7):
        trial=G+np.array([s.delta(t,x) for s,t in zip(sites,times)])
        measured=[]
        for Q in gauges:
            rate,phase,vs,weight,_=ch.evaluate(trial,Q);measured.append(float(rate.max()))
            ids=np.argsort(-rate)[:(320 if it==0 else 75)]
            b0=np.zeros(len(ids));d0=np.zeros(len(ids));A=np.zeros((len(ids),x.size))
            for l in range(4):
                high=l<2;v=vs[ids,l];q=phase[ids,l];y=G[q,ids];wy=weight[ids,l]
                base=wy*np.einsum('pi,pij,pj->p',v,y,v)
                if high:b0+=base
                else:d0+=base
                for j,t in enumerate(times):
                    sub=np.flatnonzero((q==j)&(wy>1e-12))
                    if len(sub):A[sub]+=((1. if high else -R)*wy[sub])[:,None]*sites[j].ray(ids[sub],v[sub],t,nt,k)
            rows.append(hstack([csr_matrix(A/d0[:,None]),csr_matrix(-np.ones((len(ids),1)))]));rhs.append(R-b0/d0)
        current=max(measured)
        if current<bestval:bestval=current;best=x.copy()
        if it and current<R-.018:break
        n=x.size;bounds=([(-.0017,.0017)]*(2*k)+[(-.0017,.0017)]*k)*nt
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=vstack(rows,format='csr'),b_ub=np.concatenate(rhs),
            A_eq=hstack([I,csr_matrix((I.shape[0],1))]),b_eq=np.zeros(I.shape[0]),bounds=bounds+[(-1.,0.)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        x=lp.x[:-1].reshape(nt,3,k);history.append([int(it),current,float(lp.fun)])
    trial=G+np.array([s.delta(t,x) for s,t in zip(sites,times)]);last=max(ch.evaluate(trial,Q)[0].max() for Q in gauges)
    if last<bestval:bestval=last;best=x.copy()
    C=best;L=cert.bound(C[:,:2]);smax=1. if not L else 2.**min(0,int(np.floor(np.log2(.75/float(L)))))
    print('registered physical and material coefficients for the worst free common tensor',dict(start=orig,
        predicted=bestval,history=history,variables=C.size,world_component=float(abs(C[:,2]).max()),chart_safe_maximum=smax),flush=True)
    np.savez_compressed(out/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz',coefficients=C,node_times=np.linspace(0,1,nt),safe_step=smax)
    steps=np.array([0.,.125,.375,.7,1.])*smax
    ht=np.unique(np.r_[times,(np.arange(45)+.743)/45]);sh=(59,69);zh=material(sh,.25);pz=np.vstack([material((55,63),.417),ac.extra_points(.715,9)])
    gg=material((117,127),.321);gall=[[] for s in steps];moves=[[] for s in steps];geo=[[] for s in steps];rets=[[] for s in steps]
    for t in ht:
        w=world(t);h=components(C,t)[2];Y,V=raw_normal(w,zh,b,h)
        pr=PeriodAreaReturn(Y,V,w.form.b,w.scale,sh)
        def data(q):
            y,v=raw_normal(w,q,b,h);_,u=Retract(y,w.form.b,w.scale).apply(np.zeros(6),pr.cdir[:,None]);return y,v+u[0]
        yg,vg=data(gg);inv0,_=invariants(yg,(117,127));z0,j0=registered(pz,t,layers,b,ac)
        if t in (0.,1.):ym,vm=data(lab)
        for j,s in enumerate(steps):
            if L:assert Fraction.from_float(float(s))*L<1
            cc,res,nit=pr.return_to_target(Y+s*pr.V,w.form.b,w.scale)
            z1,J=increment(z0,j0,t,C[:,:2],b,ac,float(s));y,v=data(z1)
            q=Retract(y+s*v,w.form.b,w.scale).apply(cc);T=J.swapaxes(-1,-2)@q[:,1:3]
            gall[j].append(T@T.swapaxes(1,2));g=Retract(yg+s*vg,w.form.b,w.scale).apply(cc)
            geo[j].append(prices(g,cap/10,t in (0.,1.)));vtrue,_=invariants(g,(117,127));rets[j].append([float(abs(res).max()),float(abs(vtrue-inv0).max())])
            if t in (0.,1.):moves[j].append(Retract(ym+s*vm,w.form.b,w.scale).apply(cc)[:,0])
    report=[]
    for j,s in enumerate(steps):
        g=np.array(geo[j]);v,H=price_all(np.array(gall[j]),16);q=dict(step=float(s),**v,focal=float(g[:,0].max()),ball=float(g[:,1].max()),
            diameter=g[g[:,2]>0,2].tolist(),signed=(np.array(signed(*moves[j],rec))/cap).tolist(),return_residual=np.max(rets[j],axis=0).tolist())
        report.append(q);print('actual complete held primal and dual on the new jointly moved and registered torus',q,flush=True)
        np.savez_compressed(out/('joint-field-common-tensor-'+str(j)+'.npz'),material=pz,times=ht,common=H)
    (out/'joint-world-chart-and-complete-common-tensor-return.json').write_text(json.dumps(dict(start=orig,direction=bestval,attempts=history,rows=report),default=lambda a:a.item()))
if __name__=='__main__':main()
