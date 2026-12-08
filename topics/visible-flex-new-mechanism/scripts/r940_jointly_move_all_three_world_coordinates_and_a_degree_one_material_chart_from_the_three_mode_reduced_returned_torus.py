"""Actual Cartesian and degree-one material variations after joint improvement of three physical modes and registered tensors."""
import json
from pathlib import Path
import numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from covector_world import World,IJ,material
from covector_rows import Fourier,hodge_rows,gram_columns
import covector_rows as geometry
from fixed_mark_charts import Anchors,ChartCertificate,basis_fields,clock,increment
from anchored_common import candidates,price
from common_projectors import Chords
from complete_primal import price_all
from density_mob import Family
from class_reserve import interp
from return_jets import Retract,PeriodAreaReturn,jet,invariants
from new_coordinate import ModeWorld
from mode_quotient import FREQUENCIES,quotient,physical_moments,physical_load
from shared_covector import prices,signed

SCALE=np.linalg.norm(FREQUENCIES,axis=1)

def raw_basis(z,b):
    p=b.jets(z)
    return np.stack([v*(2 if ij in ((2,0),(0,2)) else 1) for ij,v in [(ij,p[ij]) for ij in IJ]],axis=1)

def cartesian(w,z,b):
    p=raw_basis(z,b)
    return w.fields(z),np.einsum('pjk,ab->pjakb',p,np.eye(3)).reshape(len(z),6,3*b.size,3)

def gram_jac(W,z,b):
    F=b.jets(z);d=np.stack([F[1,0],F[0,1]],1)
    a=np.einsum('pai,pbk->pabik',W[:,1:3],d)
    return (a+a.swapaxes(1,2)).reshape(len(z),2,2,3*b.size)

class Real:
    def __init__(self,prior,t,b,ac,extra):
        self.prior=prior;self.t=t;self.b=b;self.ac=ac;self.extra=extra
        self.old=prior.base.old
    def fields(self,z):return self.prior.actual(z)
    def jets(self,z,third=False):return jet(self.fields(z))
    def chart(self,z):
        q,J=self.prior.base.chart(z)
        for a,C in self.extra:q,J=increment(q,J,self.t,C,self.b,self.ac,a)
        return q,J

def local(C,t):return sum(w*C[i] for i,w in clock(t,len(C)))
def embed(g,t,nt,k):
    g=np.atleast_2d(g);out=np.zeros((len(g),nt*5*k))
    if g.shape[1]!=5*k:raise ValueError('unexpected local joint dimension')
    for j,a in clock(t,nt):out[:,j*5*k:(j+1)*5*k]+=a*g
    return csr_matrix(out)
def physical(g,t,nt,k):
    g=np.atleast_2d(g);return embed(np.c_[g,np.zeros((len(g),2*k))],t,nt,k)

def physical_marks(w0,w1,fixed,weights,b,nt,cap):
    xy=[w.fields(fixed)[:,0] for w in (w0,w1)]
    phi=b.jets(fixed)[0,0]
    rows=[];v=[]
    for r in weights:
        ids=np.asarray(r['labels']);weight=np.array(r['weights']);weight/=weight.sum()
        x,y=xy[0][ids],xy[1][ids];x=x-weight@x;y=y-weight@y
        U,_,V=np.linalg.svd((x.T*weight)@y);R=(U*np.array([1.,1.,r['sign']*np.linalg.det(U@V)]))@V
        d=y-x@R;norm=np.sqrt(weight@np.sum(d*d,1));f=d*weight[:,None]/(cap*norm)
        g0=(-f@R.T).T@phi[ids];g1=f.T@phi[ids]
        rows.append(-physical(g0.ravel(),0.,nt,b.size)-physical(g1.ravel(),1.,nt,b.size));v.append(norm/cap)
    return np.array(v),vstack(rows)

def main():
    inp=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fam=Family(inp);base=np.load(inp/'geometry-reserved-canonical-conformal-controls.npz');cap=float(base['diameter_cap'])
    oc=np.load(inp/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz');ac=Anchors(oc['anchors'])
    previous=list(zip(oc['steps'],oc['coefficients']));b0=Fourier(4)
    more=np.load(inp/'positive-material-map-after-the-returned-three-mode-physical-step.npz')
    recent=list(zip(more['steps'],more['controls']));b5=Fourier(5)
    c0=np.load(inp/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    c1=np.load(inp/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
    fixed=np.load(inp/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((inp/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    tab=np.load(inp/'signed-mode-world-tensor-1.npz')
    b=Fourier(4);k=b.size;nt=13;n=nt*5*k;ref=[None,None];cache={}
    def world(t):
        if float(t) not in cache:
            o=World(fam,t,interp(t,base['times'],base['coeff']),*ref)
            if ref[0] is None:ref[:]=[o.ref_H,o.ref_area]
            zz=ModeWorld(o,t,b0,ac,previous,c0,c1)
            cache[float(t)]=Real(zz,t,b5,ac,recent)
        return cache[float(t)]
    times=np.unique(np.r_[np.linspace(0,1,27),(np.arange(13)+.483)/13]);sh=(63,71);z=material(sh,0.)
    pts=np.vstack([material((37,43),.483),ac.extra_points(.319,5)])
    foot=material((141,153),.497);geometry.world_columns=cartesian
    A=[];rhs=[];E=[];G=[];m=[];dm=[];cj=[]
    epdiag=[]
    for i,t in enumerate(times):
        w=world(t);W=w.fields(z);o=invariants(W,sh)[1];J=gram_jac(W,z,b)
        a=physical_moments(o);m.append(a);Jm=[]
        for iw in range(3):
            e=np.eye(3,dtype=complex)[iw]
            jac=[]
            for v in (e,1j*e):
                S=physical_load(o,v).reshape(len(z),2,2)
                jac.append(np.einsum('pab,pabh->h',S,J))
            Jm.append(jac[0]+1j*jac[1])
        dm.append(np.array(Jm));E.append(physical(hodge_rows(o,J),t,nt,k))
        g,M=geometry.geometric_rows(w,foot,b,cap,-1 if t==0 else 1 if t==1 else 0)
        A.append(physical(M,t,nt,k));rhs.extend(np.maximum(-g,3e-6))
        q,Jc=w.chart(pts);T=Jc.swapaxes(1,2)@w.fields(q)[:,1:3]
        G.append(T@T.swapaxes(1,2));cj.append((q,Jc))
        if t in (0.,1.):
            direction=np.random.default_rng(73101+i).normal(size=(3,k));direction/=np.linalg.norm(direction)
            dW=raw_basis(z,b)@direction.T;eps=5e-6
            v=(physical_moments(invariants(W+eps*dW,sh)[1])-physical_moments(invariants(W-eps*dW,sh)[1]))/(2*eps)
            err=float(max(abs(v-dm[-1]@direction.ravel())));epdiag.append(err)
            if err>2e-6:raise ArithmeticError(('actual unconstrained Cartesian complex mode derivative',err))
    m=np.array(m);dm=np.array(dm);G=np.array(G);ch=Chords(16);dual=candidates(ch,G);baseR=price(dual)
    # Both world and material increments enter one row for each active four-ray certificate.
    whole=[];whole_rhs=[]
    for val,ph,v,mu,_ in dual:
        ids=np.argsort(-val)[:min(400,len(val))];rows=np.zeros((len(ids),n))
        den=sum(mu[ids,l]*np.einsum('pi,pij,pj->p',v[ids,l],G[ph[ids,l],ids],v[ids,l]) for l in (2,3))
        for j,t in enumerate(times):
            w=world(t);q,J=cj[j]
            for l in range(4):
                sub=np.flatnonzero((ph[ids,l]==j)&(mu[ids,l]>1e-12))
                if not len(sub):continue
                sites=ids[sub];p=q[sites];e=np.einsum('pij,pj->pi',J[sites],v[sites,l])
                W=w.fields(p);X=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
                ray=np.einsum('pa,pai->pi',e,X);pol=b.jets(p);grad=np.stack([pol[1,0],pol[0,1]],1)
                df=np.einsum('pa,pak->pk',e,grad)
                phys=2*(ray[:,:,None]*df[:,None]).reshape(len(sites),-1)
                pos=np.einsum('pa,pabi,pi->pb',e,H,ray);tng=np.einsum('pi,pbi->pb',ray,X)
                fc=mu[sites,l]/den[sub]
                if l>=2:fc=-fc*val[sites]
                for node,we in clock(t,nt):
                    fn,gn=basis_fields(p,b,ac if node in (0,nt-1) else None)
                    mv=2*(pos[:,:,None]*fn[:,None]+tng[:,:,None]*np.einsum('pa,pak->pk',e,gn)[:,None]).reshape(len(sites),-1)
                    rows[sub,node*5*k:(node+1)*5*k]+=np.c_[phys,mv]*(fc*we)[:,None]
        whole.append(csr_matrix(rows));whole_rhs.extend(baseR-val[ids])
    motion,ma=physical_marks(world(0.),world(1.),fixed,rec,b,nt,cap);A.append(ma);rhs.extend(motion-.321)
    bank=[]
    for i in range(len(times)):
        for j in range(i):
            R,a,c,meta=quotient(m[i],m[j],SCALE);bank.append((R,i,j))
    bank.sort(reverse=True);top=bank[0][0];end=next(o for o in bank if o[1:]==(len(times)-1,0))
    M=vstack(A);A=[hstack([M,csr_matrix((M.shape[0],1))])]
    for M in whole:A.append(hstack([M,-.12*baseR*np.ones((M.shape[0],1))]))
    rhs.extend(whole_rhs)
    for rank,i,j in bank[:110]+[end]:
        R,a,c,meta=quotient(m[i],m[j],SCALE)
        g=physical((a.conj()@dm[i]).real,times[i],nt,k)+physical((c.conj()@dm[j]).real,times[j],nt,k)
        bound=end[0] if (i,j)==end[1:] else top
        A.append(hstack([g,np.array([[-bound]])]));rhs.append(bound-R)
    # Keep every improved absolute endpoint discrepancy as well as the exact joint complex condition.
    gap=abs(m[-1])-abs(m[0])
    for iw in range(3):
        a=np.conj(m[-1,iw])/abs(m[-1,iw]);c=np.conj(m[0,iw])/abs(m[0,iw])
        g=physical((a*dm[-1,iw]).real,1.,nt,k)-physical((c*dm[0,iw]).real,0.,nt,k)
        for sign in (-1,1):
            A.append(hstack([sign*g,np.array([[-abs(gap[iw])]])]))
            rhs.append(abs(gap[iw])-sign*gap[iw])
    eq=vstack(E);bound=np.tile(np.repeat([.0011,.0011,.0011,.00065,.00065],k),nt)
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=vstack(A,format='csr'),b_ub=rhs,A_eq=hstack([eq,csr_matrix((eq.shape[0],1))]),
        b_eq=np.zeros(eq.shape[0]),bounds=[(-x,x) for x in bound]+[(-.40,.02)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    C=sol.x[:n].reshape(nt,5,k);deg=ChartCertificate(ac,b).bound(C[:,3:])
    maxstep=1. if deg==0 else 2.**min(0,int(np.floor(np.log2(.87/float(deg)))))
    ss=np.array([0.,.125,.25,.5,1.])*maxstep
    print('complete Cartesian and material coupled proposal',n,epdiag,sol.fun,float(deg),motion,top,end,flush=True)
    np.savez_compressed(out/'coupled-real-cartesian-and-positive-material-torus-controls.npz',coefficients=C,time_knots=np.linspace(0,1,nt),waves=b.wave,anchors=ac.z)
    sh=(75,83);z=material(sh,0.);gp=material((153,165),.313);test=tab['material'];ht=tab['times']
    G=[[] for _ in ss];geo=[[] for _ in ss];moves=[[] for _ in ss];mm=[[] for _ in ss];res=[[] for _ in ss]
    for t in ht:
        w=world(t);ctrl=local(C,t);W=w.fields(z);V=raw_basis(z,b)@ctrl[:3].T
        op=PeriodAreaReturn(W,V,w.old.form.b,w.old.scale,sh);q,J=w.chart(test)
        def raw(p):
            Y=w.fields(p);V=raw_basis(p,b)@ctrl[:3].T
            _,extra=Retract(Y,w.old.form.b,w.old.scale).apply(np.zeros(6),op.cdir[:,None])
            return Y,V+extra[0]
        Y,Vg=raw(gp)
        if t in (0.,1.):Ym,Vm=raw(fixed)
        for j,s in enumerate(ss):
            assert Q.from_float(float(s))*deg<1
            cc,rr,_=op.return_to_target(W+s*op.V,w.old.form.b,w.old.scale)
            def act(Y,V):return Retract(Y+s*V,w.old.form.b,w.old.scale).apply(cc)
            mo=physical_moments(invariants(act(W,op.V),sh)[1]);mm[j].append(mo)
            zz,JJ=increment(q,J,t,C[:,3:],b,ac,float(s));YY,VV=raw(zz);T=JJ.swapaxes(1,2)@act(YY,VV)[:,1:3]
            G[j].append(T@T.swapaxes(1,2));geo[j].append(prices(act(Y,Vg),cap/10,t in (0.,1.)));res[j].append(max(abs(rr)))
            if t in (0.,1.):moves[j].append(act(Ym,Vm)[:,0])
    report=[]
    for j,s in enumerate(ss):
        a=np.array(mm[j]);g=np.array(geo[j]);best,H=price_all(np.array(G[j]),16);full=[]
        for i in range(len(ht)):
            for l in range(i):
                v,_,_,meta=quotient(a[i],a[l],SCALE);full.append((v,i,l,meta['branch'],meta['angle']))
        full.sort(reverse=True);end=next(e for e in full if e[1:3]==(len(ht)-1,0))
        row=dict(step=float(s),**best,complex_all=full[0],complex_endpoint=end,
            absolute_endpoint=abs(abs(a[-1])-abs(a[0])).tolist(),amplitude_span=np.ptp(abs(a),axis=0).tolist(),
            focal=g[:,0].max(),ball=g[:,1].max(),diam=g[g[:,2]>0,2].tolist(),motion=(np.array(signed(*moves[j],rec))/cap).tolist(),H_A=max(res[j]))
        print('same physical family, one phase translation, complete tensor, and both geometry signs',row,flush=True);report.append(row)
        np.savez_compressed(out/f'full-cartesian-and-material-step-{j}.npz',times=ht,z=test,m=a,target=H)
    (out/'coupled-cartesian-three-complex-modes-material-motion-and-tube.json').write_text(json.dumps(dict(trials=report,fd=epdiag),default=lambda x:x.item()))
if __name__=='__main__':main()
