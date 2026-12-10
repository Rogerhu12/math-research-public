"""Release the two physical worlds with exact finite cancellation of the quadratic metric increments."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy import sparse
from scipy.spatial import cKDTree
import clarabel
from r940_correct_world_positions_and_a_positive_material_disk_with_full_relative_tensor_cones_on_the_attained_fifth_sphere_cap import Paired,Material,World,Waist,Cap,TAU,ROLL,evaluated
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import HALF,herm
D0=2.078080000034
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def rot(v):
    v=np.asarray(v);v=v/np.linalg.norm(v);return 2*np.outer(v,v)-np.eye(3)
def position(p,y,u,t):
    w=p.w;s=(1-y)*(1+y+y*y+y**3);r=np.sqrt(s);H=herm(w.H,y);Z=herm(w.Z,y)
    h=r*(np.exp(1j*u)+dot(H,np.exp(1j*np.outer(u,w.k))))
    n=len(w.mcoef);anti=ch.chebint(w.mcoef.T,axis=0);p0=ch.chebval(-1,anti);x=(ch.chebval(1,anti)-p0)/(2*n)
    i=np.minimum((y*n).astype(int),n-1);v=2*(y*n-i)-1;g=np.r_[0,np.cumsum(x)][i]+(ch.chebval(v,anti[:,i],tensor=False)-p0[i])/(2*n)
    z=HALF+2*g+y**7*(Z[:,0]+s*dot(Z[:,1:],np.cos(np.outer(u,w.vertical_k))))
    out=np.column_stack((h.real,h.imag,z))
    if t:
        b=p.bank;ww=(np.exp(1j*np.outer(u,b.mode))*np.where(b.cs,-1j,1)).real
        B=b.rad(y)[:,3:]@p.c*r[:,None]**b.q*ww
        out+=(1-y**3)[:,None]**3*p.waist.jets(u,t)[0]+np.column_stack([B[:,b.ax==i].sum(1) for i in range(3)])
    return out*p.scale
def spline(m,y,u):
    S=m.r(y)[:,3:-3];D=m.r(y,1)[:,3:-3];E=m.r(y,2)[:,3:-3];e=np.exp(1j*np.outer(u,m.mod))*np.where(m.sine,-1j,1)
    a=e.real;b=(1j*m.mod*e).real;c=-m.mod**2*a
    return [(U[:,:,None]*W[:,None,:]).reshape(len(y),-1) for U,W in ((S,a),(D,a),(S,b),(E,a),(D,b),(S,c))]
def registered(p,m,c,y,u,t):
    if not t:return np.stack((position(p,y,u,0),)+p.val(y,u,0),axis=1)
    a,b=np.split(c,2);phi=[np.column_stack((B@a,TAU*(B@b))) for B in spline(m,y,u)]
    Y,U=(np.column_stack((y,u))+phi[0]).T;dy=phi[1]+[1.,0.];du=phi[2]+[0.,1.]
    P,Q,X,M,Z=p.val(Y,U,t);first=lambda v:P*v[:,0,None]+Q*v[:,1,None]
    def second(v,w,z):return X*(v[:,0]*w[:,0])[:,None]+M*(v[:,0]*w[:,1]+v[:,1]*w[:,0])[:,None]+Z*(v[:,1]*w[:,1])[:,None]+first(z)
    return np.stack((position(p,Y,U,t),first(dy),first(du),second(dy,dy,phi[3]),second(dy,du,phi[4]),second(du,du,phi[5])),axis=1)
def weights(p,y):
    a,r=p.frame(y);m=p.w.mass(y);i=np.minimum((p.p*y).astype(int),p.p-1);my=ch.chebval(2*(p.p*y-i)-1,p.mc1[:,i],tensor=False);ry=-2*y**3/r
    d=y**6+r*r*m*m;dp=6*y**5-4*y**3*m*m+2*r*r*m*my
    return a,r,ry,a*(.5*dp/d-ry/r)
def normalized(weights,V):
    a,r,ry,ap=(v[:,None] for v in weights);P=V[:,1];Q=V[:,2]
    return np.stack((V[:,0],P/a,Q/r,V[:,3]/a**2-P*ap/a**3,V[:,4]/(a*r)-Q*ry/(a*r*r),V[:,5]/r**2+P*ry/(a*a*r)),axis=1)
def tensor(v):
    T=v[:,1:3];G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G));N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    b=np.einsum('bij,bj->bi',v[:,3:6],N);B=np.stack((b[:,[0,1]],b[:,[1,2]]),axis=1);k,U=np.linalg.eigh(L@B@L.swapaxes(1,2))
    return G,L,N,k,L.swapaxes(1,2)@U
class Samples:
    def __init__(self,p,m,chart,ys,us):
        self.p=p;Y,U=np.meshgrid(ys,us,indexing='ij');self.y=Y.ravel();self.u=U.ravel();self.shape=Y.shape
        buckets=[]
        for j in range(0,len(self.y),256):
            y=self.y[j:j+256];u=self.u[j:j+256];w=weights(p,y)
            buckets.append(np.stack([normalized(w,registered(p,m,chart,y,u,t)) for t in (0.,.15)]))
        self.base=np.concatenate(buckets,axis=1);self.cur=self.base.copy()
    def fields(self,bank,ids):
        y=self.y[ids];u=self.u[ids];return normalized(weights(self.p,y),np.stack(spline(bank,y,u),axis=1))
    def apply(self,bank,coeff,R,alpha):
        trial=self.cur.copy()
        for j in range(0,len(self.y),384):
            sl=slice(j,j+384);d=self.fields(bank,sl)@coeff
            trial[0,sl]+=alpha*d;trial[1,sl]+=alpha*(d@R.T)
        return trial
def price(v,r,balls=False):
    states=[tensor(z) for z in v];g,l=states[0][:2];G=states[1][0];eig=np.linalg.eigvalsh(l@G@l.swapaxes(1,2))-1
    shape=np.stack([r*abs(s[3]).max(axis=1) for s in states]);support=np.stack([dot(z[:,0],s[2]) for z,s in zip(v,states)])
    d=dict(peak=float(abs(eig).max()),focal=shape.max(axis=1).tolist(),support=support.min(axis=1).tolist())
    if balls:
        extra=[]
        for z,st in zip(v,states):
            X=z[::4,0];N=st[2][::4];ref=np.array([1,1,-1]);X=np.r_[X,X*ref];N=np.r_[N,N*ref];rim=np.flatnonzero(abs(z[:,0,2]-HALF)<1e-12)
            if not len(rim):raise ValueError('missing true cylindrical join')
            for depth in np.linspace(-HALF,HALF,9):
                X=np.r_[X,np.column_stack((z[rim,0,:2],np.full(len(rim),depth)))];N=np.r_[N,st[2][rim]]
            tree=cKDTree(X);lo=1.;far=0.
            for sign in (1,-1):
                d0,ii=tree.query(X+sign*r*N,k=10);ds=X[ii]-X[:,None];norm=dot(ds,ds);ratio=2*r*sign*np.einsum('nki,ni->nk',ds,N)/np.maximum(norm,1e-24);far=max(far,float(ratio.max()))
            lo=float(cKDTree(X-r*N).query(X+r*N,k=1)[0].min()/(2*r));extra.append([far,lo])
        d['held_ordinary_and_opposite']=extra
    return d,np.max(abs(eig),axis=1),shape
def local_ids(A,shape,count):
    from scipy.ndimage import maximum_filter
    a=A.reshape(shape);ii=np.flatnonzero(a==maximum_filter(a,size=(7,5),mode=('nearest','wrap')));ix=np.argsort(A[ii])[-count:]
    return list(ii[ix])
def delta_rows(T,basis,axes):
    return np.stack((2*T[:,0,axes]*basis[:,0],T[:,0,axes]*basis[:,1]+T[:,1,axes]*basis[:,0],2*T[:,1,axes]*basis[:,1]),axis=1)
def operators(s,bank,ids,R):
    v=s.cur[:,ids];A=v[0,:,1:3];B=v[1,:,1:3];L=np.linalg.inv(np.linalg.cholesky(A@A.swapaxes(1,2)));U=L@A;T=L@B;E=T@T.swapaxes(1,2)-np.eye(2)
    basis=s.fields(bank,ids);cols=np.repeat(basis[:,1:3],3,axis=2);axes=np.tile(np.arange(3),basis.shape[2]);W=L@cols
    return E,delta_rows(T@R-U,W,axes),delta_rows(U,W,axes)
def curvature_rows(s,bank,ids,R,r):
    V=s.cur[:,ids];J=s.fields(bank,ids);axes=np.tile(np.arange(3),J.shape[2]);j=np.repeat(J,3,axis=2);rows=[];vals=[]
    for Z,O in zip(V,(np.eye(3),R)):
        G,L,N,k,VV=tensor(Z);T=Z[:,1:3];S=Z[:,3:6]
        C=(S@T.swapaxes(1,2))@np.linalg.inv(G);nn=(N@O)[:,axes]
        for c in (0,1):
            z=VV[:,:,c];v=z[:,0,None];w=z[:,1,None];f=v*j[:,1]+w*j[:,2];ut=(np.einsum('ni,nij->nj',z,T)@O)[:,axes]
            S0=v*v*j[:,3]+2*v*w*j[:,4]+w*w*j[:,5];cs=v*v*C[:,0]+2*v*w*C[:,1]+w*w*C[:,2]
            b=(S0-cs[:,0,None]*j[:,1]-cs[:,1,None]*j[:,2])*nn-2*k[:,c,None]*f*ut
            ok=r*abs(k[:,c])>.83
            if np.any(ok):rows.extend(b[ok]*(r*np.sign(k[ok,c]))[:,None]);vals.extend(r*abs(k[ok,c]))
    return np.asarray(rows),np.asarray(vals)
def solve(s,bank,ids,feet,R,r,eps,trust):
    E,J,H=operators(s,bank,ids,R);n=J.shape[-1];f,val=curvature_rows(s,bank,feet,R,r)
    scale=trust/np.maximum(1,np.maximum(abs(J).max(axis=(0,1)),abs(f).max(axis=0)));forms=[];rhs=[];cones=[]
    for sign in (-1,1):
        M=eps*np.eye(2)+sign*E;A=(eps*H+sign*J)*scale
        # -Ax+s=b yields epsilon Hlin plus signed metric difference and a scalar slack.
        q=np.stack((.5*(A[:,0]+A[:,2]),.5*(A[:,0]-A[:,2]),A[:,1]),axis=1)
        forms.append(sparse.hstack((sparse.csc_matrix(-q.reshape(-1,n)),np.tile([-1.,0,0],len(M))[:,None]),format='csc'))
        rhs.append(np.column_stack((M.trace(axis1=1,axis2=2)/2,(M[:,0,0]-M[:,1,1])/2,M[:,0,1])).ravel())
        cones.extend(clarabel.SecondOrderConeT(3) for _ in M)
    I=sparse.eye(n,format='csc')
    for A,b in ((sparse.csc_matrix(f*scale),.987-val),(I,np.ones(n)),(-I,np.ones(n))):
        forms.append(sparse.hstack((A,sparse.csc_matrix((len(b),1))),format='csc'));rhs.append(b);cones.append(clarabel.NonnegativeConeT(len(b)))
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=160
    rr=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.0003),0.],format='csc'),np.r_[np.zeros(n),1.],sparse.vstack(forms,format='csc'),np.concatenate(rhs),cones,opts).solve()
    if str(rr.status) not in ('Solved','AlmostSolved'):return None,None
    return (scale*np.asarray(rr.x[:-1])).reshape(-1,3),dict(slack=float(rr.x[-1]),target=eps)
def amplitude(bank,c):
    a=float(np.linalg.norm(c.reshape(bank.nr,len(bank.mod),3),axis=2).sum(1).max())
    return a*(1+1e-11)+1e-13
def check(s,bank,r):
    ids=np.arange(13)*117+27;R=rot([.61,.4,1.]);e,J,H=operators(s,bank,ids,R)
    c=.00031*np.sin(np.arange(J.shape[-1])*1.77).reshape(-1,3);v=s.cur[:,ids].copy();q=s.fields(bank,ids)@c;v[0]+=q;v[1]+=q@R.T
    G0,L,*_=tensor(s.cur[0,ids]);g0=tensor(v[0])[0];g1=tensor(v[1])[0];pred=e[:,[0,0,1],[0,1,1]]+J@c.ravel()
    actual=L@(g1-g0)@L.swapaxes(1,2);gap=float(abs(actual[:,[0,0,1],[0,1,1]]-pred).max())
    hlin=np.eye(2)[None]+np.stack((np.column_stack(((H@c.ravel())[:,0],(H@c.ravel())[:,1])),np.column_stack(((H@c.ravel())[:,1],(H@c.ravel())[:,2]))),axis=1)
    dT=L@q[:,1:3];gaph=float(abs(L@g0@L.swapaxes(1,2)-hlin-dT@dT.swapaxes(1,2)).max())
    print('FINITE AFFINE DIFFERENCE AND INITIAL LOWER PENCIL',gap,gaph,flush=True)
    if max(gap,gaph)>5e-12:raise ValueError('finite Gram identity')
def run(root,out):
    out.mkdir(exist_ok=True);wf,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');cf,=root.rglob('actual-joint-015-physical-and-material.npz');d=np.load(cf)
    p=Paired(World(wf),Waist(World(wf)),d['world'],int(d['ns']),int(d['mm']));m=Material(int(d['material_radial']),int(d['material_angular']));chart=d['material'];bank=Material(15,5);n=bank.nk
    w=Samples(p,m,chart,np.r_[0.,(np.arange(79)+.486)/79,1-2e-7],TAU*(np.arange(127)+.177)/127)
    h=Samples(p,m,chart,np.unique(np.r_[0.,np.arange(0,18)/1024,(np.arange(128)+.374)/128,np.arange(21)/21,1-1e-7]),TAU*(np.arange(179)+.411)/179)
    src_hash=hashlib.sha256(cf.read_bytes()).hexdigest();print('ACTUAL JOINT PARENT',src_hash,flush=True)
    _,_,_,k,_=tensor(h.base[0]);kg=k.prod(1)
    for mask in (h.y>0,(h.y>0)&(h.y<1/512),(h.y>0)&(h.y<.07)):
        idx=np.flatnonzero(mask)
        print('INITIAL GAUSS EXTREMA',[(float(kg[j]),float(h.y[j]),float(h.u[j])) for j in [idx[np.argmin(kg[idx])],idx[np.argmax(kg[idx])]]],flush=True)
    check(w,bank,ROLL);z0=np.zeros((n,3));zt=z0.copy();r=ROLL;price0,_,_=price(h.cur,r,True);prev=price0['peak'];print('ORIGINAL',json.dumps(price0),flush=True)
    axes=[[0,0,1],[1,.3,.8],[.15,1,.6],[1,.9,-.2],[.7,-.8,.7],[1,0,.14],[0,1,.17]]
    hist=[];increments=[];trust=.035;bad=0
    for it in range(19):
        p0,spec,sh=price(w.cur,r);ids=set(local_ids(spec,w.shape,95));fids=set()
        for v in sh:fids.update(local_ids(v,w.shape,76));fids.update(np.argsort(v)[-35:])
        ids.update(np.argsort(spec)[-52:]);ids=np.array(sorted(ids));fids=np.array(sorted(fids))
        axis=axes[it%len(axes)];R=rot(axis);dc,meta=solve(w,bank,ids,fids,R,r,.88*prev,trust);accepted=False
        if dc is not None:
            for j in range(12):
                a=2.**-j;c=z0+a*dc;amp=amplitude(bank,c);rr=(D0+2*amp)/10
                if amp>.013:continue
                trial=w.apply(bank,dc,R,a);pp,_,_=price(trial,rr)
                if pp['peak']>=prev-2e-7 or max(pp['focal'])>.992 or min(pp['support'])<.26:continue
                held=h.apply(bank,dc,R,a);ph,_,_=price(held,rr,True)
                if ph['peak']>=prev-2e-7 or max(ph['focal'])>.992 or min(ph['support'])<.26 or any(q[0]>1.001 or q[1]<.99997 for q in ph['held_ordinary_and_opposite']):continue
                w.cur=trial;h.cur=held;z0=c;zt+=a*(dc@R.T);r=rr;prev=ph['peak'];accepted=True;bad=0;hist.append(dict(step=it,alpha=a,axis=axis,price=ph,linear=meta,D0_upper=D0+2*amp,radius=r,initial_amplitude_bound=amp))
                increments.append(a*dc.copy());np.savez_compressed(out/'actual-common-rotated-two-cap-updates.npz',initial=z0,endpoint=zt,increments=np.asarray(increments),bank_radial=bank.n,bank_angular=5,base_world=d['world'],base_material=chart,ns=d['ns'],mm=d['mm'],source_sha=src_hash,axes=np.array([j['axis'] for j in hist]))
                print('ACCEPTED BOTH PHYSICAL CAPS',json.dumps(hist[-1]),flush=True);trust=min(.055,1.16*trust);break
        if not accepted:
            bad+=1;print('RETAIN BOTH PHYSICAL CAPS',it,meta,flush=True)
            if bad%6==0:trust*=.35
    y=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7])
    fine=Samples(p,m,chart,y,TAU*(np.arange(233)+.719)/233);v=fine.base.copy()
    for j in range(0,len(fine.y),384):
        sl=slice(j,j+384);B=fine.fields(bank,sl);v[0,sl]+=B@z0;v[1,sl]+=B@zt
    end,spec,shape=price(v,r,True);ind=int(spec.argmax());end['worst_registered']=[float(fine.y[ind]),float(fine.u[ind])]
    end.update(steps=len(hist),new_D0_upper=float(10*r),terminal_material_lower=.63714224,terminal_image_lower=.2940554-amplitude(bank,z0),source_sha=src_hash)
    print('INDEPENDENT COMPLETE TWO WORLD RETURN',json.dumps(end),flush=True)
    (out/'common-rotated-actual-report.json').write_text(json.dumps(dict(history=hist,independent=end),separators=(',',':')))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
