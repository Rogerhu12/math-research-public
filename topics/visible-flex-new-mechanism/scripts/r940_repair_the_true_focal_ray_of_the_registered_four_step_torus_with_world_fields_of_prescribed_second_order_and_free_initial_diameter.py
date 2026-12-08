"""Geometry phase I on the actual physical return; center and first jets of each focal patch vanish."""
import json
import math
from pathlib import Path
import time
import numpy as np
from scipy import sparse
import clarabel
import r940_move_the_registered_material_net_in_world_space_by_its_full_metric_and_levi_civita_connection_under_all_physical_guards as previous
film,phys=previous.film,previous.phys
R=.94880;DCAP=9.4815
unit=phys.unit


def dot(a,b):return np.einsum('...i,...i->...',a,b,optimize=True)


def curv(W,details=False):
    T=W[:,1:3];G=T@T.swapaxes(1,2);B=np.linalg.inv(np.linalg.cholesky(G))
    n=phys.spin(W);ii=np.einsum('pid,pd->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    s,v=np.linalg.eigh(B@ii@B.swapaxes(1,2))
    if details:return s,B.swapaxes(1,2)@v,n
    return 1/abs(s).max(1)


def middle_grid(n,m,shift=(0.,0.)):
    return (phys.grid(n,m).reshape(-1,2)+[shift[0]/n,shift[1]/m])%1


class Repair:
    def __init__(self,world,labels):
        self.w=world;self.base=world.initial;self.labels=np.asarray(labels);self.cache={}
        self.width=np.tile([.31,.72],len(labels))
        self.nd=len(self.width)+6;self.aff=np.array([np.eye(3),np.diag([1.,-1.,0.]),np.diag([.5,.5,-1.]),
                    [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
    def state(self,t):return self.w.m.at(float(t))
    def center(self,t):
        if t not in self.cache:
            st=self.state(t);f=st.world(st.b@self.base,self.labels)[0]
            self.cache[t]=(np.repeat(f[:,0],2,axis=0),np.repeat(phys.spin(f),2,axis=0))
        return self.cache[t]
    def deform(self,W,t,C,der=False):
        P,N=self.center(t);b=film.tbase(t);c=b@C
        A=np.eye(3)+np.einsum('k,kij->ij',c[-6:],self.aff);out=W@A.T
        if der:
            V=np.empty((*W.shape,self.nd));V[:,:,:,-6:]=np.einsum('pjd,aid->pjia',W,self.aff,optimize=True)
        T=W[:,1:3]
        for i,(center,n,width) in enumerate(zip(P,N,self.width)):
            y=W[:,0]-center;ym=y-n[None,:]*(y@n)[:,None];inv=1/width**2
            k=dot(ym,ym)/2;e=np.exp(-.5*dot(y,y)*inv)
            grad=e[:,None]*(ym-(k*inv)[:,None]*y)
            jets=np.empty((len(W),6));jets[:,0]=k*e;jets[:,1:3]=np.einsum('pd,pid->pi',grad,T,optimize=True)
            d=y[:,None,:]*inv
            for j,(a,z) in enumerate(((0,0),(0,1),(1,1)),3):
                ta,tb=T[:,a],T[:,z];ya=dot(y,ta)*inv;yb=dot(y,tb)*inv
                ta_tb=dot(ta,tb)
                second=ta_tb-(ta@n)*(tb@n)-dot(ym,ta)*yb-dot(ym,tb)*ya+k*(ya*yb-inv*ta_tb)
                jets[:,j]=e*second+dot(grad,W[:,j])
            out+=c[i]*jets[:,:,None]*n
            if der:V[:,:,:,i]=jets[:,:,None]*n
        return (out,V,b) if der else out
    def raw(self,t,p,C):
        st=self.state(t);w=st.world(st.b@self.base,p)[0]
        return self.deform(w,t,C)
    def registered(self,t,p,C,net=None):
        if net is None:net=previous.net2(p,self.w.m.anchors)
        x=self.w.field(t,p,self.base,net,False)[0]
        return self.deform(x,t,C)
    def map_bound(self,C):
        return float(np.max(2.4*(abs(C[:,:-6])*self.width).sum(1)+abs(C[:,-6:]).sum(1)))


def signed(W,i,j):
    n=phys.spin(W);d=W[i,0]-W[j,0];l=dot(d,d);x=dot(d,n[i]);y=dot(d,n[j]);h=n[i]-n[j]
    return np.r_[1-2*R*abs(x)/l,1-2*R*abs(y)/l,1-(2*R*abs(x+y)+R**2*dot(h,h))/l]


def local(W):
    stat,(f,i,j)=phys.geometry(W);return f,i,j,stat


def setup(body):
    zero=body.initial;p=middle_grid(71,39);q=middle_grid(87,49,(.23,.17));labels=np.vstack([p,q])
    worst=np.ones(len(labels))*9.;ts=np.linspace(0,1,25)
    for t in ts:
        st=body.m.at(t);w=st.world(st.b@zero,labels)[0];worst=np.minimum(worst,curv(w))
    pool=np.argsort(worst);out=[]
    for i in pool:
        x=labels[i]
        if all(np.linalg.norm(((x-y+.5)%1-.5)/[.039,.088])>1. for y in out):out.append(x)
        if len(out)==30:break
    return np.array(out),[float(worst.min()),labels[worst.argmin()].tolist()]


def refine(obj,C,h,p,scale):
    best=np.array(p);s=np.asarray(scale)
    for i in range(4):
        arr=(best+np.array(np.meshgrid(np.arange(-2,3),np.arange(-2,3))).reshape(2,-1).T*s)%1
        w=obj.raw(h,arr,C);v=curv(w);k=v.argmin();best=arr[k];s*=.38
    return best,float(v[k])


def metrics(m,C,ts,points,history=False):
    rows=[];records=[];imin=0;macro=[];diam0=[];vox=[]
    for k,t in enumerate(ts):
        W=m.raw(t,points,C);f,i,j,stat=local(W)
        ind=np.argmin(curv(W));p,r=refine(m,C,t,points[ind],[1/145,1/83])
        g=min(stat['ordinary'],stat['opposite']);rows.append([min(r,stat['focal']),g])
        records.append((float(t),p))
        if t in (0,1):
            dia,pair=phys.diameter(W);diam0.append(dia);vox.append(points[pair].tolist())
            w=m.registered(t,m.w.m.anchors,C);macro.append(np.linalg.norm(w[1,0]-w[0,0]))
    vals=np.array(rows);mar=abs(macro[1]-macro[0])/2
    # Each is dimensionless and evaluated against the same work radius and initial cap.
    slack=[vals[:,0].min()/R-1,vals[:,1].min()/R-1,(DCAP-diam0[0])/DCAP,(mar-.3*DCAP-.008)/DCAP]
    diag=dict(focal=float(vals[:,0].min()),remote=float(vals[:,1].min()),initial_D=float(diam0[0]),terminal_D=float(diam0[1]),macro=float(mar),
        slack=list(map(float,slack)),worst=float(min(slack)),focal_at=[records[np.argmin(vals[:,0])][0],*records[np.argmin(vals[:,0])][1].tolist()],
        sampled_diameter_labels=vox)
    return diag,records


def cone(m,C,ts,pt,contacts):
    nd,n=m.nd,C.size;rows=[];rhs=[]
    def group(g,h,b):
        q=np.einsum('t,ka->kta',b,np.atleast_2d(g),optimize=True).reshape(-1,n)
        rows.append(np.column_stack([-q,np.ones(len(q))]));rhs.append(np.atleast_1d(h))
    for t in ts:
        st=m.state(t)
        pp=np.vstack([pt,*[q for h,q in contacts if abs(h-t)<1e-12]])
        z=st.world(st.b@m.base,pp)[0];ww=m.deform(z,t,C)
        ids,i,j,stat=local(ww);ids=np.unique(np.r_[ids,np.arange(len(pt),len(pp))])
        pairs=np.unique(np.c_[i,j],axis=0)
        if len(pairs)>65:pairs=pairs[:65]
        di=phys.diameter(ww)[1] if t==0 else []
        ix=np.unique(np.r_[ids,pairs.ravel(),di]).astype(int);loc={a:k for k,a in enumerate(ix)}
        y,V,b=m.deform(z[ix],t,C,True);fi=np.array([loc[k] for k in ids])
        sig,P,N=curv(y[fi],True);vv=np.moveaxis(V[fi],-1,1);T=y[fi,1:3]
        nraw=np.cross(T[:,0],T[:,1]);ln=np.linalg.norm(nraw,axis=1)
        dn=np.cross(vv[:,:,1],T[:,None,1])+np.cross(T[:,None,0],vv[:,:,2]);dn=(dn-N[:,None]*np.einsum('pki,pi->pk',dn,N)[:,:,None])/ln[:,None,None]
        dII=np.einsum('pkid,pd->pki',vv[:,:,3:],N)+np.einsum('pid,pkd->pki',y[fi,3:],dn)
        dII=dII[:,:,[0,1,1,2]].reshape(len(fi),nd,2,2)
        dG=vv[:,:,1:3]@T[:,None].swapaxes(-1,-2)+T[:,None]@vv[:,:,1:3].swapaxes(-1,-2)
        for k in (0,1):
            u=P[:,:,k];ds=np.einsum('pi,pkij,pj->pk',u,dII-sig[:,None,k,None,None]*dG,u,optimize=True)
            for ss in (-1.,1.):group(ss*R*ds,1+ss*R*sig[:,k],b)
        i=np.array([loc[k] for k in pairs[:,0]]);j=np.array([loc[k] for k in pairs[:,1]])
        r=signed(y,i,j);J=np.empty((len(r),nd));d=1e-5
        for k in range(nd):J[:,k]=(signed(y+d*V[:,:,:,k],i,j)-signed(y-d*V[:,:,:,k],i,j))/(2*d)
        group(J,r,b)
        if len(di):
            i,j=(loc[k] for k in di);v=y[i,0]-y[j,0];l=np.linalg.norm(v)
            group(-(v/l)@(V[i,0]-V[j,0])/DCAP,1-l/DCAP,b)
    M=sparse.csr_matrix(np.concatenate(rows));y=np.concatenate(rhs);I=sparse.eye(n+1,format='csr')
    trust=np.r_[np.tile(np.r_[np.full(nd-6,.004),np.full(6,.0006)],9),.04]
    A=sparse.vstack([M,I,-I],format='csc');bounds=np.r_[y,trust,trust]
    P=sparse.diags(np.r_[np.tile(np.r_[np.full(nd-6,.12),np.full(6,9.)],9),1e-7],format='csc')
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=95
    ans=clarabel.DefaultSolver(P,np.r_[np.zeros(n),-1.],A,bounds,[clarabel.NonnegativeConeT(len(bounds))],opt).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(ans.status))
    return np.asarray(ans.x[:-1]).reshape(C.shape),dict(status=str(ans.status),margin=float(ans.x[-1]),rows=len(bounds))


def main():
    tic=time.monotonic();world=previous.World();labels,old=setup(world);m=Repair(world,labels)
    C=np.zeros((9,m.nd));ts=np.linspace(0,1,17);times=np.linspace(0,1,33)
    pt=middle_grid(57,31);fine=middle_grid(73,41,(.121,.14));base,refs=metrics(m,C,times,fine);best=base.copy();extra=list(refs)
    hlog=[];hold=(phys.grid(83,49).reshape(-1,2)+[.121/83,.149/49])%1
    H=world.m.H(hold);B=np.linalg.inv(np.linalg.cholesky(H));atlas=previous.net2(hold,world.m.anchors)
    def spectrum(z,ts):
        peak=0.;rel=0.
        for t in ts:
            F=m.registered(t,hold,z,atlas);T=B@F[:,1:3];ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
            peak=max(peak,float(abs(np.log(ev)).max()));rel=max(rel,float(abs(ev-1).max()))
        return [peak,rel]
    g0=spectrum(C,ts);sp=g0
    for k in range(6):
        tstep=sorted(set(ts.tolist()+[best['focal_at'][0]]))
        d,ci=cone(m,C,tstep,pt,extra);row=dict(index=k,proposed=ci,accepted=False,tries=[])
        if d is None:hlog.append(row);break
        for alpha in (1.,.5,.25,.125,.0625,.03125):
            z=C+alpha*d
            if m.map_bound(z)>.45:continue
            q,rec=metrics(m,z,times,fine);extra+=rec
            if q['worst']<=best['worst']+1.5e-7 or q['macro']<.3*DCAP+.008:
                row['tries'].append([alpha,q['worst'],q['focal'],q['remote'],q['initial_D']]);continue
            gs=spectrum(z,ts)
            if gs[0]>g0[0]+.002:row['tries'].append([alpha,'fixed metric',gs]);continue
            best=q;sp=gs;C=z;row.update(accepted=True,alpha=alpha,actual=q,gram=gs);break
        hlog.append(row);print('REAL JET REPAIR',k,row,flush=True)
        np.savez_compressed('actual-focal-repair-field-on-the-whole-registered-torus.npz',controls=C,labels=labels,widths=m.width)
        Path('real-geometry-phase-one-history.json').write_text(json.dumps(hlog))
        if not row['accepted'] or best['worst']>2e-5:break
    last,rec=metrics(m,C,np.linspace(0,1,49),middle_grid(93,53,(.39,.29)))
    ret=dict(initial_geometry=base,accepted=sum(r['accepted'] for r in hlog),held=best,independent=last,original_gram=g0,new_gram=sp,
             independent_gram=spectrum(C,np.linspace(0,1,49)),ambient_lipschitz_upper=m.map_bound(C),sampled_old_minimum=old,
             seconds=time.monotonic()-tic)
    Path('actual-focal-repair-and-both-time-endpoint-witnesses.json').write_text(json.dumps(ret))
    print('RESULT '+json.dumps(ret,separators=(',',':')),flush=True)
if __name__=='__main__':main()
