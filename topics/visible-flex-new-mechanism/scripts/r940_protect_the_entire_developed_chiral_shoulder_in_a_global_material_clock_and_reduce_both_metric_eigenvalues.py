"""Use globally invertible comparison charts which keep the genuine full negative strip and both seats fixed."""
import hashlib,json,sys
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import bmat,csr_matrix,eye
import r940_develop_a_whole_negative_periodic_cauchy_strip_on_the_repaired_nonharmonic_chiral_cap as gc
j=gc.j
PI=np.pi


class World:
    def __init__(self,data,cfg):
        p=gc.Parent(data,cfg);d=gc.Developed.__new__(gc.Developed);d.core=p.core
        d.rows=data["gc_shared_delta_jet"];d.a=float(data["gc_radial_scale"]);d.lam=float(data["gc_rate"])
        d.zmax=float(data["gc_zmax"]);d.nr=len(d.rows)-1;d.n=d.rows.shape[1];d.dz=d.zmax/d.nr;d.du=2*PI/d.n
        self.core_y,self.outer_y=map(float,data["gc_blend"]);self.map=gc.Blend(p,d,self.core_y,self.outer_y)

    def jets(self,t,u):
        return np.concatenate([self.map.jets(t[i:i+480],u[i:i+480]) for i in range(0,len(t),480)],axis=1)


class Protected(j.chart.Shear):
    def __init__(self,cfg,b):
        super().__init__(cfg);self.b=b
        k=np.r_[np.zeros(4),np.arange(1,self.n-3)/(self.n-3),np.ones(4)]*(b-self.a)+self.a
        self.knots=k;self.sp=BSpline(k,np.eye(self.n),3,extrapolate=False)


def exact_bound(co,sh,old):
    # The layout uses clamped uniform knots. For the new splice y<=.08,
    # pi/2-arcsin(.08)-.012>1.47. For the original upper endpoint the span exceeds 1.55.
    lower=Fr(155 if old else 147,100);n=sh.n
    k=[Fr(0)]*4+[Fr(i,n-3) for i in range(1,n-3)]+[Fr(1)]*4
    def rows(x):return [[Fr(float(v)) for v in row] for row in np.pad(x.reshape(n-6,-1),((3,3),(0,0)))]
    a,b=map(rows,np.split(co,2));harm=list(map(int,sh.harm))
    rad=max(sum(abs(3*(c-d)) for c,d in zip(a[i+1],a[i]))/((k[i+4]-k[i+1])*lower) for i in range(n-1))
    ang=max(sum(abs(v*h) for v,h in zip(row,harm)) for row in b)
    if max(rad,ang)>=1:raise ArithmeticError(("chart control lacks orientation",float(rad),float(ang)))
    return [float(rad),float(ang)]


def conjugate(grid,layers,shape,b,lower):
    q,J,scale,sz=grid;q=q.copy();J=J.copy()
    active=q[:,0]<b;t=q[active,0];u=q[active,1];gap=shape.b-b
    def change(t):
        v,du,_=j.installed.step((t-lower)/(b-lower))
        return t+gap*v,1+gap*du/(b-lower)
    old,d=change(t);a=np.column_stack((old,u));L=J[active].copy();L[:,0]*=d[:,None]
    for co in layers:a,L=shape.apply(a,L,co)
    if np.any(a[:,0]<0) or np.any(a[:,0]>shape.b+2e-12):raise ArithmeticError("invariant cutoff disk")
    left=np.zeros(len(t));right=np.full(len(t),b)
    for _ in range(52):
        mid=(left+right)/2;val,_=change(mid);sg=val<a[:,0]
        left=np.where(sg,mid,left);right=np.where(sg,right,mid)
    nt=(left+right)/2;val,der=change(nt)
    if np.max(abs(val-a[:,0]))>3e-14:raise ArithmeticError("radial inverse")
    a[:,0]=nt;L[:,0]/=der[:,None];q[active]=a;J[active]=L
    return q,J,scale,sz


def evaluate(world,shape,state,derivative=False):
    q,J,sc,sz=state;n,m=sz
    F=world.jets(q[:,0],q[:,1]);U=np.einsum("njc,njk->nck",F[1:3].transpose(1,0,2),J)/sc[:,None,:]
    G=U.swapaxes(1,2)@U;H=G.reshape(n,m,2,2).mean(axis=1)
    W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),m,axis=0)
    eig,Q=np.linalg.eigh(W@G@W.swapaxes(1,2));vv=np.stack((1-eig[:,0],eig[:,1]-1))
    ix=np.unravel_index(np.argmax(vv),vv.shape)
    price={"peak":float(vv[ix]),"rms":float(np.sqrt((vv*vv).mean())),"point":q[ix[1]].tolist(),
           "min_J":float(np.linalg.det(J).min()),"spectrum":[float(eig.min()),float(eig.max())]}
    if not derivative:return vv,None,price
    basis,bt,bu=shape.bases(q[:,0],q[:,1]);dirs=W.swapaxes(1,2)@Q;allm=[]
    for k in range(2):
        col=F[1+k];ht=F[3+k];hu=F[4+k];terms=[]
        for r in range(2):
            B=((ht*J[:,0,r,None]+hu*J[:,1,r,None])[:,:,None]*basis[:,None,:]
               +col[:,:,None]*(bt*J[:,0,r,None]+bu*J[:,1,r,None])[:,None,:])/sc[:,r,None,None]
            terms.append(B)
        x=np.einsum("ni,nip->np",2*U[:,:,0],terms[0]);z=np.einsum("ni,nip->np",2*U[:,:,1],terms[1])
        y=np.einsum("ni,nip->np",U[:,:,0],terms[1])+np.einsum("ni,nip->np",U[:,:,1],terms[0])
        center=lambda a:np.repeat(a.reshape(n,m,-1).mean(axis=1),m,axis=0)
        X,Y,Z=map(center,(x,y,z));out=[]
        for h,sg in enumerate((-1,1)):
            a=dirs[:,0,h,None];b=dirs[:,1,h,None];l=eig[:,h,None]
            out.append(sg*(a*a*(x-l*X)+2*a*b*(y-l*Y)+b*b*(z-l*Z)))
        allm.append(np.stack(out))
    return vv,np.concatenate(allm,axis=2),price


def apply(sh,st,co):
    q,J=sh.apply(st[0],st[1],co)
    return q,J,*st[2:]


def minimax(v,A,trust):
    n=A.shape[1];scale=np.maximum(.01,np.max(abs(A),axis=0));I=eye(n)
    C=bmat([[csr_matrix(A/scale),None,csr_matrix(-np.ones((len(v),1)))],
            [I,-I,None],[-I,-I,None],[None,csr_matrix(np.ones((1,n))),None]],format="csr")
    sol=linprog(np.r_[np.zeros(n),np.full(n,3e-5),1.],A_ub=C,b_ub=np.r_[-v,np.zeros(2*n),trust],
                bounds=[(-.05,.05)]*n+[(0,.05)]*n+[(0,None)],method="highs")
    return sol.x[:n]/scale if sol.success else None


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());fi=next(Path(sys.argv[2]).rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    d=np.load(fi);w=World(d,cfg);b=np.arccos(w.core_y)
    old=j.chart.Shear(cfg);c=dict(cfg);c.update(radial_basis=22,chart_band=8);sh=Protected(c,b)
    inc=d["comparison_layers"];old_bounds=[exact_bound(a,old,True) for a in inc]
    gs=[j.chart.grid(*shape,offset) for shape,offset in zip((cfg["chart_work"],cfg["chart_guard"],cfg["chart_audit"]),(.383,.761,1.129))]
    seeds=[];best=None
    for t in cfg["conjugacy_starts"]:
        st=conjugate(gs[1],inc,old,b,t);p=evaluate(w,sh,st)[2];seeds.append([t,p])
        if best is None or p["peak"]<best[0]:best=(p["peak"],t)
    start=best[1];work,guard,audit=(conjugate(g,inc,old,b,start) for g in gs)
    price0=evaluate(w,sh,guard)[2];audit0=evaluate(w,sh,audit)[2]
    layers=[];bounds=[];actual=[];hot=[set(),set()]
    for step in range(cfg["steps"]):
        v,A,oldwork=evaluate(w,sh,work,True);pg=evaluate(w,sh,guard)[2]
        ids=j.ids_for(v,work[3],220)
        for h in range(2):hot[h].update(map(int,ids[h]))
        vv=np.concatenate([v[h,sorted(hot[h])] for h in range(2)])
        aa=np.vstack([A[h,sorted(hot[h])] for h in range(2)])
        ok=False
        for trust in (.9,.33,.08,.02):
            co=minimax(vv,aa,trust)
            if co is None:continue
            amount=max(sh.limits(co))
            if amount>.65:co*=.65/amount
            for half in range(8):
                cc=co*2.**(-half);wr=apply(sh,work,cc)
                tr,_,pw=evaluate(w,sh,wr)
                for h in range(2):hot[h].add(int(tr[h].argmax()))
                if pw["peak"]>=oldwork["peak"]-1e-8:continue
                gr=apply(sh,guard,cc);p=evaluate(w,sh,gr)[2]
                if p["peak"]>=pg["peak"]-1e-8:continue
                bounds.append(exact_bound(cc,sh,False));actual.append([step,trust,half,pw,p])
                layers.append(cc);work,guard=wr,gr;ok=True;break
            if ok:break
        if not ok:break
    for co in layers:audit=apply(sh,audit,co)
    p=evaluate(w,sh,guard)[2];a=evaluate(w,sh,audit)[2]
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    save=dict(d);save.update(protected_comparison_layers=np.array(layers),conjugacy_start=start,
                              protected_layer_basis=np.array([sh.n,sh.band]),protected_radial_end=b)
    np.savez_compressed(out/"chiral-cauchy-world-and-its-protected-whole-disk-clock.npz",**save)
    report={"world_member":hashlib.sha256(fi.read_bytes()).hexdigest(),"true_core_y":w.core_y,"conjugacy_start":start,
       "conjugacy_prices":seeds,"before":price0,"after":p,"independent_before":audit0,"independent_after":a,
       "steps":len(layers),"old_exact_derivative_bounds":old_bounds,"new_bounds":bounds,"actual":actual}
    (out/"full-trace-registered-clock.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("actual","new_bounds","conjugacy_prices")}))

if __name__=="__main__":main()
