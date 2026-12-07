"""Jointly change both initial and later positions and their periodic material azimuths on the inward-elbow sphere."""
import json, time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree, ConvexHull, distance
from scipy.linalg import eigh
import forearms as f

R=.992
D=9.92
HUB=np.array([-7.5,-5.4,-3.8,-2.35,-1.20,0,1.20,2.35,3.8,5.4,7.5])
WIDTH=2.13
NB=len(HUB)*5
NC=2*NB*4

def basis(s,u):
    z=(s[:,None]-HUB)/WIDTH
    m=np.maximum(0,1-z*z)
    p=m**4
    ps=-8*z*m**3/WIDTH
    pss=(-8*m**3+48*z*z*m*m)/WIDTH**2
    j=np.arange(5)//2
    az=np.stack([np.ones_like(u),np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)],axis=1)
    au=np.stack([u*0,-np.sin(u),np.cos(u),-2*np.sin(2*u),2*np.cos(2*u)],axis=1)
    auu=-az*np.array([0,1,1,4,4])
    return np.stack([(q[:,:,None]*a[:,None,:]).reshape(len(s),-1) for q,a in ((p,az),(ps,az),(p,au),(pss,az),(ps,au),(p,auu))],axis=1)

def compose(w,v):
    E=w.copy()
    E[:,1]=w[:,1]+v[:,1,None]*w[:,2]
    E[:,2]=(1+v[:,2,None])*w[:,2]
    E[:,3]=w[:,3]+2*v[:,1,None]*w[:,4]+v[:,1,None]**2*w[:,5]+v[:,3,None]*w[:,2]
    E[:,4]=(1+v[:,2,None])*(w[:,4]+v[:,1,None]*w[:,5])+v[:,4,None]*w[:,2]
    E[:,5]=(1+v[:,2,None])**2*w[:,5]+v[:,5,None]*w[:,2]
    return E

def sites(n,m,shift):
    d=f.C/2;end=f.END;be=f.BEND;small=f.EL;cap=f.H/f.R0
    # Include all tube profiles and both sides of each curvature ramp as well as smooth interior points.
    grid=np.linspace(-f.POLE+.021,f.POLE-.021,n)
    seam=np.unique(np.r_[d+np.array([-.25,-.041,-.019,0,small*.29,small*.71,small,.024,.19]),
        d+be+np.array([-.13,-small,-.55*small,-.16*small,0,.033]),
        end+np.array([-.09,0,cap*.19,cap*.66,cap,.09])])
    y=np.unique(np.r_[grid,seam,-seam]);v=2*np.pi*(np.arange(m)+shift)/m
    return np.stack(np.meshgrid(y,v,indexing='ij'),-1).reshape(-1,2)

def centers():
    slab=[(0.,0.)]
    for rad,shift in ((1.,.21),(2.54,.31)):
        for i in range(5):
            a=2*np.pi*(i+shift)/5
            slab.append((rad*np.cos(a),rad*np.sin(a)))
    return np.array([[x,y,z] for x in (-3.55,-1.72,0.,1.72,3.55) for y,z in slab])
CENTERS=centers()
RAD=2.28
def ambient(w):
    d=w[:,0,None,:]-CENTERS[None,:,:];m=np.maximum(0.,1-np.einsum('nbv,nbv->nb',d,d)/RAD**2)
    # Use the actual world two-jet for every scalar and its positive denominator.
    ds=np.einsum('nbv,nv->nb',d,w[:,1]);du=np.einsum('nbv,nv->nb',d,w[:,2]);h1=-10*m**4/RAD**2;h2=80*m**3/RAD**4
    bs=h1*ds;bu=h1*du
    values=[m**5,bs,bu]
    for i,j,n,d1,d2 in ((1,1,3,ds,ds),(1,2,4,ds,du),(2,2,5,du,du)):
        q=np.einsum('nbv,nv->nb',d,w[:,n])+np.einsum('nv,nv->n',w[:,i],w[:,j])[:,None]
        values.append(h1*q+h2*d1*d2)
    y=np.stack(values,axis=1);h=y.sum(axis=2);h[:,0]+=.12
    b=np.empty_like(y);b[:,0]=y[:,0]/h[:,0,None]
    b[:,1]=(y[:,1]-b[:,0]*h[:,1,None])/h[:,0,None];b[:,2]=(y[:,2]-b[:,0]*h[:,2,None])/h[:,0,None]
    for i,j,n in ((1,1,3),(1,2,4),(2,2,5)):
        b[:,n]=(y[:,n]-b[:,0]*h[:,n,None]-b[:,i]*h[:,j,None]-b[:,j]*h[:,i,None])/h[:,0,None]
    return b
class Grid:
    def __init__(self,points):
        self.s,self.u=points.T;self.B=basis(self.s,self.u);self.cache={}
    def base(self,t):
        # All six source charts have only harmonics 0 and 1 in u; these three evaluations recover the complete angle dependence.
        if t not in self.cache:
            plus=f.native(t,self.s,self.u)[0];minus=f.native(t,self.s,self.u+np.pi)[0];q=f.native(t,self.s,self.u+np.pi/2)[0]
            c=(plus+minus)/2;self.cache[t]=(c,plus-c,q-c)
        return self.cache[t]
    def read(self,t,z,physical=False):
        C,U,V=self.base(t);co=(1-t)*z[0]+t*z[1]
        v=np.zeros((len(self.s),6)) if physical else self.B@co[:,-1]
        a=v[:,0,None,None];bare=C+np.cos(a)*U+np.sin(a)*V
        basis0=ambient(bare);Y=bare+basis0@co[:,:3]
        w=compose(Y,v);B=compose(basis0,v)
        E=np.zeros_like(w)
        if not physical:
            E[:,0]=Y[:,2];E[:,1]=Y[:,4]+v[:,1,None]*Y[:,5];E[:,2]=(1+v[:,2,None])*Y[:,5]
        return Field(self,t,w,E,B)
class Field:
    def __init__(self,grid,t,w,e,spatial):
        self.grid=grid;self.t=t;self.w=w;self.e=e;self.spatial=spatial
        self.T=w[:,1:3];self.G=self.T@self.T.transpose(0,2,1)
        A=np.cross(self.T[:,1],self.T[:,0]);self.N=A/np.linalg.norm(A,axis=1)[:,None]
    def grad(self,ids,L):
        b=self.grid.B[ids];e=self.e[ids]
        spatial=np.einsum('nkb,nkv->nbv',self.spatial[ids],L,optimize=True)
        B=np.einsum('nkv,nkv->n',L,e);ls,lu,lss,lsu,luu=[L[:,i] for i in range(1,6)]
        E,Es,Eu=[e[:,i] for i in range(3)]
        dot=lambda a,b:np.sum(a*b,axis=1)
        v=np.stack([B,dot(ls,E)+2*dot(lss,Es)+dot(lsu,Eu),dot(lu,E)+dot(lsu,Es)+2*dot(luu,Eu),dot(lss,E),dot(lsu,E),dot(luu,E)],axis=1)
        w=np.concatenate([spatial,np.einsum('nkb,nk->nb',b,v)[:,:,None]],axis=2).reshape(len(ids),-1)
        return np.hstack([(1-self.t)*w,self.t*w])
    def curv(self):
        h=-np.einsum('nv,nkv->nk',self.N,self.w[:,3:]);Q=np.stack([h[:,0],h[:,1],h[:,1],h[:,2]],axis=-1).reshape(-1,2,2)
        return gen(Q,self.G)
    def curv_grad(self,ids,v,k):
        w=self.w[ids];N=self.N[ids];coef=np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],1)
        Q=np.einsum('nk,nkv->nv',coef,w[:,3:]);T=np.einsum('nk,nkv->nv',v,w[:,1:3])
        al=np.linalg.solve(self.G[ids],(w[:,1:3]@Q[:,:,None]))[:,:,0]
        L=np.zeros_like(w);L[:,1:3]=al[:,:,None]*N[:,None,:]-2*k[:,None,None]*v[:,:,None]*T[:,None,:]
        L[:,3:]=-coef[:,:,None]*N[:,None,:]
        return self.grad(ids,L)
    def gram_grad(self,ids,v):
        T=np.einsum('na,nav->nv',v,self.T[ids])
        L=np.zeros((len(ids),6,3));L[:,1:3]=2*v[:,:,None]*T[:,None,:];return self.grad(ids,L)

def gen(G,H):
    c=np.linalg.cholesky(H);iv=np.linalg.inv(c);h=iv@G@iv.transpose(0,2,1)
    k,v=np.linalg.eigh((h+h.transpose(0,2,1))/2);return k,iv.transpose(0,2,1)@v
def picked(x,n):
    n=min(len(x),n);return np.argpartition(x,len(x)-n)[-n:]

def clock(z):
    co=z[:,:,-1].reshape(2,len(HUB),5)
    # Exact angular derivative bound for the periodic map at every material point and every time.
    return 1-np.max(np.sum(np.hypot(co[:,:,1],co[:,:,2])+2*np.hypot(co[:,:,3],co[:,:,4]),axis=1))
def geometry(w,linear,allpairs=False):
    x=w.w[:,0];N=w.N;kv,vec=w.curv()
    F=[];b=[];violation=R*np.max(abs(kv))-1
    if linear:
        for j,sg in ((0,-1),(1,1)):
            sel=picked(sg*kv[:,j],90)
            F.extend(R*sg*w.curv_grad(sel,vec[sel,:,j],kv[sel,j]));b.extend(1-R*sg*kv[sel,j])
    def sparse_load(ids,force,normal_force):
        T=w.T[ids];loads=np.zeros((len(ids),6,3));loads[:,0]=force
        a=np.linalg.solve(w.G[ids],T@normal_force[:,:,None])[:,:,0]
        loads[:,1:3]=-a[:,:,None]*w.N[ids,None,:];return w.grad(ids,loads)
    for a,c,rad in ((R,0.,R),(-R,0.,R),(R,-R,2*R)):
        p=x+a*N;q=x+c*N
        # The same foot gives exact equality and carries zero differential. Select distinct true neighboring feet instead.
        ds,ix=cKDTree(q).query(p,k=4)
        ds[ix==np.arange(len(x))[:,None]]=np.inf;j=np.argmin(ds,axis=1);near=ix[np.arange(len(x)),j]
        dif=p-q[near];d=np.linalg.norm(dif,axis=1);violation=max(violation,float(np.max(1-d/rad)))
        if linear:
            sel=picked(1-d/rad,48);js=near[sel];v=dif[sel]/(rad*d[sel,None])
            F.extend(-sparse_load(sel,v,a*v)+sparse_load(js,v,c*v));b.extend(d[sel]/rad-1)
    return float(violation),F,b,[float(kv.min()),float(kv.max())]

def audit(z,grid,ts,linear=False):
    w0=grid.read(0.,z);w1=grid.read(1.,z);M=(w0.G+w1.G)/2
    obj=-1;peaks=[];geo=[];rows=[];geor=[];geob=[]
    for t in ts:
        w=w0 if t==0 else (w1 if t==1 else grid.read(float(t),z))
        lam,d=gen(w.G,M);err=np.max(abs(lam-1),axis=1);obj=max(obj,float(err.max()))
        peaks.append([float(t),float(err.max()),int(np.argmax(err))])
        val,gr,gb,kr=geometry(grid.read(float(t),z,physical=True),linear);geo.append([float(t),val,*kr]);geor.extend(gr);geob.extend(gb)
        if linear:
            for j,sg in ((0,-1),(1,1)):
                g=sg*(lam[:,j]-1);sel=picked(g,95);near=np.flatnonzero(g>g.max()-.0015);sel=np.unique(np.r_[sel,near[np.linspace(0,len(near)-1,min(len(near),145)).astype(int)]]);v=d[sel,:,j]
                Gt=w.gram_grad(sel,v);H=(w0.gram_grad(sel,v)+w1.gram_grad(sel,v))/2
                # Put exact derivative of the eigenvalue through both physical endpoints into the local LP.
                rows.extend(zip(sg*(Gt-lam[sel,j,None]*H),g[sel]))
                ties=sel[np.abs(lam[sel,0]-lam[sel,1])<1e-8]
                if len(ties):
                    for a in (.25*np.pi,.75*np.pi):
                        v=np.cos(a)*d[ties,:,0]+np.sin(a)*d[ties,:,1]
                        LL=np.einsum('na,nab,nb->n',v,w.G[ties],v);HH=(w0.gram_grad(ties,v)+w1.gram_grad(ties,v))/2
                        rows.extend(zip(sg*(w.gram_grad(ties,v)-LL[:,None]*HH),sg*(LL-1)))
    return dict(peak=obj,rows=rows,geo_rows=geor,geo_b=geob,physical=max(q[1] for q in geo),time_peaks=peaks,curv=geo)
def quick(z,grid,ts):
    w0=grid.read(0.,z);w1=grid.read(1.,z);m=(w0.G+w1.G)/2;rec=[]
    for t in ts:
        w=grid.read(float(t),z);k,_=gen(w.G,m);rec.append(float(np.max(abs(k-1))))
    return max(rec),rec

def full_bound(c):
    # Nonnegative normalized compact kernels sum to less than one on all of R^3.
    return float(np.max(np.linalg.norm(c[:,:3],axis=1)))

def derivative_test():
    rng=np.random.default_rng(127);g=Grid(np.array([[-4.3,.41],[-1.29,1.27],[.11,2.61],[3.21,4.08],[5.6,5.56]]))
    z=rng.normal(size=(2,NB,4))*.00021;v=rng.normal(size=z.shape)*.013;t=.37;q=g.read(t,z);W=rng.normal(size=q.w.shape);W[:,3:]=0.
    a=(g.read(t,z+1e-5*v).w-g.read(t,z-1e-5*v).w)/(2e-5)
    f=np.sum(a*W,axis=(1,2));h=q.grad(np.arange(len(a)),W)@v.ravel();jets=float(abs(f-h).max())
    q=g.read(t,z,physical=True);ke,kv=q.curv();J=q.curv_grad(np.arange(len(a)),kv[:,:,1],ke[:,1])
    kd=(g.read(t,z+1e-5*v,physical=True).curv()[0][:,1]-g.read(t,z-1e-5*v,physical=True).curv()[0][:,1])/(2e-5);foc=float(abs(kd-J@v.ravel()).max())
    assert max(jets,foc)<2e-7,(jets,foc)
    return [jets,foc]
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic();fd=derivative_test()
    model=Grid(sites(44,42,.17));guard=Grid(sites(63,69,.63));held=Grid(sites(82,89,.935))
    ts=np.linspace(0,1,7);vg=np.linspace(0,1,11);zt=np.zeros((2,NB,4));z=zt.copy();steps=[]
    first=audit(z,guard,vg);training0=quick(z,model,ts)[0];held0=quick(z,held,np.linspace(0,1,17))[0]
    for it in range(10):
        tr=audit(z,model,ts,True);rr=tr['rows'];ir=np.array([x[0] for x in rr]);base=np.array([x[1] for x in rr])
        Ag=np.array(tr['geo_rows']);bg=np.array(tr['geo_b'])
        V=np.vstack([np.column_stack([ir,-np.ones(len(ir))]),np.column_stack([Ag,np.zeros(len(Ag))])])
        rhs=np.r_[-base,np.maximum(0.,bg-2e-7)]
        # Column scaling separates physical lengths from angular movements. Additional true physical paths are checked in line search.
        box=np.r_[np.tile([.0045,.0045,.0045,.04],NB),np.tile([.046,.046,.046,.04],NB)]
        prog=linprog(np.r_[np.zeros(NC),1.],A_ub=V,b_ub=rhs,bounds=[(max(-rr,-.0048-vv),min(rr,.0048-vv)) if ii<NB*4 and ii%4<3 else (-rr,rr) for ii,(rr,vv) in enumerate(zip(box,z.ravel()))]+[(0,1)],method='highs')
        row=dict(iteration=it,status=prog.message,base=tr['peak']);accepted=False
        if prog.success:
            from scipy import sparse
            target=tr['peak']-.65*max(0.,tr['peak']-float(prog.x[-1]))
            unit=sparse.eye(NC,format='csr');M=sparse.csr_matrix(V[:,:-1]);ZB=sparse.csr_matrix((M.shape[0],NC))
            W=sparse.vstack([sparse.hstack([M,ZB]),sparse.hstack([unit,-unit]),sparse.hstack([-unit,-unit])],format='csr')
            clean=linprog(np.r_[np.zeros(NC),1/box],A_ub=W,b_ub=np.r_[rhs-V[:,-1]*target,np.zeros(2*NC)],bounds=[(max(-rr,-.0048-vv),min(rr,.0048-vv)) if ii<NB*4 and ii%4<3 else (-rr,rr) for ii,(rr,vv) in enumerate(zip(box,z.ravel()))]+[(0,None)]*NC,method='highs')
            delta=(clean.x[:NC] if clean.success else prog.x[:-1]).reshape(z.shape);row['linear_peak']=float(prog.x[-1]);row['minimum_norm_cleaned']=bool(clean.success);row['trials']=[]
            for sc in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
                zz=z+sc*delta
                if clock(zz)<=.15 or 9.902329+2*full_bound(zz[0])>D:continue
                tar=quick(zz,guard,vg)[0];modelnew=quick(zz,model,ts)[0]
                if tar>=first['peak']-1e-9 or modelnew>=tr['peak']-1e-9:continue
                chk=audit(zz,guard,vg);row['trials'].append([sc,tar,chk['physical']])
                if chk['physical']<3e-8:
                    z=zz;first=chk;accepted=True;row['accepted']=sc;break
        print('INWARD_AMBIENT_JOINT',json.dumps(row),flush=True);steps.append(row)
        if not accepted:break
    last=audit(z,held,np.linspace(0,1,17));L0=np.max(np.linalg.norm(z[0,:,:3],axis=1));maxdis=max(full_bound(c) for c in z)
    # Whole physical displacement bound independent of material registration, by partitioning s into short intervals and bounding B.
    notes={k:v for k,v in last.items() if k not in ('rows','geo_rows','geo_b')};summary=dict(actual_jet_and_curvature_gradient_fd=fd,runtime=time.monotonic()-tic,accepted=sum('accepted' in q for q in steps),held_before=held0,
        new_held=notes,train_start=training0,all_time_material_angular_speed_lower=float(clock(z)),whole_space_displacement_bound=float(maxdis),initial_image_displacement_bound=full_bound(z[0]),
        complete_motions_by_poles_and_initial_bound={'initial_diameter_upper':9.902329+2*full_bound(z[0]),'material_lower':3.004266,'image_lower':(10.4358136-9.902329)/2-full_bound(z[0])},
        domain='Full closed sphere with unchanged open pole caps. Physical displacement coefficients and periodic registration coefficients at both time endpoints are unknown. Common tensor is the true pointwise arithmetic mean of the two unknown endpoint metrics. Rolling and curvature constraints in the solve are finite tests.')
    np.savez_compressed(out/'inward-elbow-true-ambient-world-and-periodic-material-fields.npz',coeff=z,material_centers=HUB,material_width=WIDTH,world_centers=CENTERS,world_radius=RAD,t=np.linspace(0,1,17),
       material_sites=np.stack([held.s,held.u],axis=1),work_steps=json.dumps(steps),summary=json.dumps(summary))
    (out/'joint-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('INWARD_AMBIENT_JOINT_FINAL',json.dumps(summary),flush=True)
if __name__=='__main__':main()
