"""Fit both physical Gram eigenvalues on one spherical material disk using a global smooth map and a changing embedded sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from flint import arb
import r940_construct_smooth_centered_angular_charts_on_the_two_integral_physical_spheres_and_price_their_rotation_invariant_area_data as smooth
import r940_move_the_two_invariant_physical_endpoint_using_centered_conformal_rotations_and_both_marked_intrinsic_route_banks as parent

free=parent.free
joint=parent.joint


def frames(n):
    phi=np.arctan2(n[:,1],n[:,0]);rho=np.hypot(n[:,0],n[:,1])
    return np.stack((np.c_[n[:,2]*np.cos(phi),n[:,2]*np.sin(phi),-rho],np.c_[-np.sin(phi),np.cos(phi),np.zeros_like(phi)]),axis=2)


def physical(sc,n):
    g,x=sc.metric(n)[:2];E=joint.local_frame(n)
    return E@g@E.transpose(0,2,1),x


def normalize(x):
    return x/np.linalg.norm(x,axis=1)[:,None]



def rotation_form(q):
    v=q[1:];a,b,c=v
    cross=np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])
    return (q[0]**2-v@v)*np.eye(3)+2*np.outer(v,v)+2*q[0]*cross


def smooth_motion(x,y,weights,sign):
    # Smooth upper bound on the signed quaternion maximum gives a lower bound on the true minimum.
    w=weights/weights.sum();xc=(x-w@x)*np.array([1.,1.,sign]);yc=y-w@y
    cov=(xc*w[:,None]).T@yc
    E=np.eye(4);di=np.array([rotation_form(e) for e in E])
    mat=np.array([[np.sum((rotation_form(v+q)-di[i]-di[j])*cov)/2 for j,q in enumerate(E)] for i,v in enumerate(E)])
    ev,U=np.linalg.eigh(mat);tau=.003;weights4=np.exp((ev-ev[-1])/tau)
    upper=ev[-1]+tau*np.log(weights4.sum());weights4/=weights4.sum()
    rot=np.einsum('i,ijk->jk',weights4,np.array([rotation_form(v) for v in U.T]))
    d=np.sqrt(max(1e-20,w@(np.sum(xc*xc,axis=1)+np.sum(yc*yc,axis=1))-2*upper))
    return d,w[:,None]*(yc-xc@rot)/d



class ContactBank:
    def __init__(self,axes):
        self.axes=axes;self.points=[];self.n=joint.sphere(5)[0];self.raw=free.first.last.RawGeometry(axes,self.n)
    @staticmethod
    def fields(B,sc,r):
        u,g,h,a,b,c=B@sc.c;x=g/u;y=h/u;v=1+x*x+y*y
        tr=(a+c-(a*x*x+2*b*x*y+c*y*y)/v)/np.sqrt(v)
        gap=np.sqrt(np.maximum(0,tr*tr-4*(a*c-b*b)/v**2))
        return np.stack((sc.s+(sc.d-r)*(tr+gap)/2,sc.s-(sc.d+r)*(gap-tr)/2,sc.s+(sc.d-r)*u*np.sqrt(v)),axis=1)
    def separate(self,sc,r):
        from scipy.optimize import minimize
        v=self.fields(self.raw.B,sc,r)
        for j in range(3):
            found=[]
            for i in np.argsort(v[:,j]):
                n=self.n[i]
                if any(n@q>.998 for q in found):continue
                frame=frames(n[None])[0]
                def point(z):
                    a=n+frame@z;return a/np.linalg.norm(a)
                def value(z):
                    return self.fields(free.first.last.RawGeometry(self.axes,point(z)[None]).B,sc,r)[0,j]
                ans=minimize(value,np.zeros(2),method='L-BFGS-B',bounds=[(-.055,.055)]*2,options=dict(ftol=2e-14,gtol=1e-8,maxiter=25))
                pt=point(ans.x);found.append(n)
                if all(pt@q<1-1e-12 for q in self.points):self.points.append(pt)
                if len(found)==2:break
        ids=np.unique(np.argsort(v,axis=0)[:64].ravel())
        self.small=free.first.last.RawGeometry(self.axes,np.vstack((self.n[ids],self.points)))
    def budget(self,sc):
        return np.minimum(self.raw.budget(sc),self.small.budget(sc))


class Grid:
    def __init__(self,n,sc0,L):
        self.n=n;self.H,self.P,self.Q=smooth.basis(n,L);self.xp=frames(n)
        g0,self.x=physical(sc0,n);P=self.xp.transpose(0,2,1)@g0@self.xp
        b=np.linalg.inv(np.linalg.cholesky(P)).transpose(0,2,1)
        self.A=self.P*b[:,0,0,None]+self.Q*b[:,1,0,None]
        self.B=self.P*b[:,0,1,None]+self.Q*b[:,1,1,None]

    def evaluate(self,c,sc):
        Z=self.H@c;r=np.linalg.norm(Z,axis=1);u=Z/r[:,None]
        a,b=self.A@c,self.B@c;ua=(u*a).sum(axis=1);ub=(u*b).sum(axis=1)
        v=(a-u*ua[:,None])/r[:,None];w=(b-u*ub[:,None])/r[:,None]
        T=np.stack((v,w),axis=2);G,x=physical(sc,u);eig,V=np.linalg.eigh(T.transpose(0,2,1)@G@T)
        jac=np.einsum('ij,ij->i',u,np.cross(v,w))
        return np.log(np.maximum(1e-30,eig)),jac,r,(u,x,G,T,V,a,b,ua,ub)

    def design(self,c,sc,shapes,weights,with_map=True):
        if warm:gb.separate(sc,r0)
        spec,det,r,pack=self.evaluate(c,sc);u,x,G,T,V,a,b,ua,ub=pack
        n=len(u);k=len(c);K=len(shapes);N=K+(3*k if with_map else 0)
        eig=np.exp(spec);S=np.zeros((n,2,N));Y=np.zeros((n,3,N));uv=T@V
        for j,(sm,sp,delta) in enumerate(shapes):
            gm,xm=physical(sm,u);gp,xp=physical(sp,u)
            S[:,:,j]=np.einsum('nki,nkl,nli->ni',uv,(gp-gm)/(2*delta),uv)/eig
            Y[:,:,j]=(xp-xm)/(2*delta)
        if with_map:
            E=frames(u);eps=2e-6;dG=np.empty((n,2,3,3));dX=np.empty((n,3,2))
            for i in range(2):
                gp,xp=physical(sc,normalize(u+eps*E[:,:,i]));gm,xm=physical(sc,normalize(u-eps*E[:,:,i]))
                dG[:,i]=(gp-gm)/(2*eps);dX[:,:,i]=(xp-xm)/(2*eps)
            dXX=dX@E.transpose(0,2,1)
            for h in range(3):
                e=np.eye(3)[h];du=(e[None]-u*u[:,h,None])/r[:,None]
                dGc=np.einsum('nm,nmij->nij',np.einsum('nji,nj->ni',E,du),dG)
                cols=slice(K+h,None,3)
                dx=np.einsum('nij,nj->ni',dXX,du);Y[:,:,cols]=dx[:,:,None]*self.H[:,None,:]
                for m in range(2):
                    v0=V[:,0,m];v1=V[:,1,m];t=uv[:,:,m];gt=(G@t[:,:,None])[:,:,0]
                    st=ua*v0+ub*v1;raw=a*v0[:,None]+b*v1[:,None];aut=np.sum(raw*du,axis=1)
                    dy=(-du*st[:,None]-u*aut[:,None]-t*u[:,h,None])/r[:,None]
                    u1=np.sum(gt*du,axis=1);u2=(np.einsum('ni,nij,nj->n',t,dGc,t)+2*np.sum(gt*dy,axis=1))/eig[:,m]
                    S[:,m,cols]=((2*u1/eig[:,m])[:,None]*(v0[:,None]*self.A+v1[:,None]*self.B)+u2[:,None]*self.H)
        grad=[];mags=[]
        for s,wt in zip((1,-1),weights):
            val,d=smooth_motion(self.x,x,wt,s);mags.append(val)
            grad.append(np.einsum('ni,nik->k',d,Y))
        self.position_derivative=Y
        return S,np.array(grad),np.array(mags)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz');new=get('centered-rotations-and-physical-endpoint-changes-on-the-real-two-invariant-sphere.npz')
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    v=old['donor'];axes=world['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    quad,w=joint.quad(120);tab=m.tab(quad);raw=free.first.last.RawGeometry(axes,quad)
    z=raw.B@old['coeff'][0];_,_,A,M,_=free.geo.moments(z,np.zeros_like(z),raw.B@v,w,0.,0.,True);ref=[M,M*M-4*np.pi*A]
    pure=lambda c:free.prev.Section(m,c,float(bal['offset']),tab,w,v,ref)
    j,tt=ch['interval'],ch['local_time'];sc0=pure((1-tt)*old['coeff'][j]+tt*old['coeff'][j+1]+np.mean(ch['beta'])*v)
    sc0.s=float(arb(ch['s']).mid());sc0.d=float(arb(ch['d']).mid())
    sc=pure(new['coeff'][-1]);rot=new['rotations'][-1];mesh,F=joint.sphere(4)[:2]
    c0=free.Chart(sc0,mesh,np.array(F));c1=free.Chart(sc,mesh,np.array(F))
    n,_,w0=smooth.gauss(32,69);y0=c1.raw_at(c0.at_raw(n)[0]@rot.T)[0];L=cfg['degree'];H=smooth.basis(n,L)[0];c=H.T@(w0[:,None]*y0)
    warm=cfg.get('four_step_parent',False)
    if warm:
        prev=get('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')
        sc=pure(prev['physical'][-1]);oldmap=prev['angular'][-1];c[:]=0.;c[:len(oldmap)]=oldmap
    # Avoid poles in the analytic longitude basis. Both grids cover the poles by limits.
    from scipy.spatial.transform import Rotation
    gn=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([.041,.089,-.031]).as_matrix()
    gn1=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec([-.033,.042,.063]).as_matrix()
    wsgrid=Grid(gn,sc0,L);fine=Grid(gn1,sc0,L)
    guard=joint.sphere(4)[0];gb=free.first.last.RawGeometry(axes,guard);gtable=m.tab(guard)
    if warm:gb=ContactBank(axes)
    D=np.eye(48)[:cfg['physical']].T;K=D.shape[1];N=K+len(c)*3
    nmode=np.repeat(np.concatenate([np.full(2*j+1,max(1,j)) for j in range(L+1)]),3)
    r0=.80762;limit=.3*8.07614+.0003
    history=[];physical_rows=[];maps=[];tries=[];audit=[];checked=False
    score=lambda peak,mg,rad:peak+14*max(0,limit-min(mg))+65*max(0,r0-min(rad))
    for it in range(cfg['steps']+1):
        spec,det,r,pack=wsgrid.evaluate(c,sc);weights=[free.weights(wsgrid.x,pack[1],s,90) for s in (1,-1)]
        mags=[smooth_motion(wsgrid.x,pack[1],wt,s)[0] for wt,s in zip(weights,(1,-1))];rb=gb.budget(sc)
        E,df,rf,post=fine.evaluate(c,sc);wf=[free.weights(fine.x,post[1],s,70) for s in (1,-1)]
        mf=[smooth_motion(fine.x,post[1],wt,s)[0] for wt,s in zip(wf,(1,-1))]
        history.append([it,np.max(abs(spec)),*mags,*rb,det.min(),r.min()]);audit.append([it,np.max(abs(E)),*mf,df.min(),rf.min()])
        physical_rows.append(sc.c.copy());maps.append(c.copy());print('SINGLE SMOOTH MAP AND PHYSICAL DOUBLE GRAM',history[-1],audit[-1],flush=True)
        np.savez_compressed(out/'actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz',physical=physical_rows,angular=maps,axes=axes,history=history,audit=audit,tries=tries,weights=weights,initial=gn)
        if it==cfg['steps']:break
        # Both shape sides of every coefficient differential recompute the two real Steiner parameters.
        h=cfg['delta'];directions=[np.r_[0.,D[:,i]] for i in range(K)]
        s0=sc.c.copy();shapes=[(pure(s0-h*d),pure(s0+h*d),h) for d in directions]
        S,J,mag=wsgrid.design(c,sc,shapes,weights)
        if not checked:
            rng=np.random.default_rng(1739);vdir=rng.normal(size=N);vdir/=np.linalg.norm(vdir)
            a=c+2e-6*vdir[K:].reshape(-1,3);b=c-2e-6*vdir[K:].reshape(-1,3)
            sp=pure(s0+2e-6*np.r_[0.,D@vdir[:K]]);sm=pure(s0-2e-6*np.r_[0.,D@vdir[:K]])
            pp=wsgrid.evaluate(a,sp);mm=wsgrid.evaluate(b,sm)
            jj=(pp[0]-mm[0])/4e-6;err=np.max(abs(jj-S@vdir))
            dq=[(smooth_motion(wsgrid.x,pp[3][1],w,s)[0]-smooth_motion(wsgrid.x,mm[3][1],w,s)[0])/4e-6 for s,w in zip((1,-1),weights)]
            point_error=np.max(abs((pp[3][1]-mm[3][1])/4e-6-wsgrid.position_derivative@vdir))
            print('POSITION AND SIGNED SUPPORT DIRECTION',point_error,dq,J@vdir,flush=True)
            print('INDEPENDENT SMOOTH MAP AND TRUE WORLD DIRECTIONAL CHECK',err,max(abs(dq-J@vdir)),flush=True);assert err<.006 and max(abs(dq-J@vdir))<.002;checked=True
        gv=free.first.actual.guards(sc,gtable,r0);ix=np.unique(np.argpartition(gv,36,axis=0)[:36].ravel())
        if warm:
            fv=gb.fields(gb.small.B,sc,r0+.00007)
            gf=np.stack([(gb.fields(gb.small.B,sp,r0+.00007)-gb.fields(gb.small.B,sm,r0+.00007))/(2*delta) for sm,sp,delta in shapes],axis=2)
            G=np.pad(gf.reshape(-1,K),((0,0),(0,N-K)))
        else:
            fv,gf=free.first.actual.guards(sc,m.tab(guard[ix]),r0,True);G=np.pad(gf.reshape(-1,48)@D,((0,0),(0,N-K)))
        rows=[];bnd=[]
        for matrix,res,col in [(S.reshape(-1,N),-spec.ravel(),0),(-S.reshape(-1,N),spec.ravel(),0),(-J,mag-limit,1),(-G,fv.ravel(),2)]:
            B=np.pad(matrix,((0,0),(0,3)));B[:,N+col]=-1;rows.append(B);bnd.extend(res)
        bounds=[(-cfg['physical_step'],cfg['physical_step'])]*K+[(-cfg['map_step']/q,cfg['map_step']/q) for q in nmode]+[(0,None)]*3
        sol=linprog(np.r_[np.zeros(N),1.,14.,65.],A_ub=csr_matrix(np.vstack(rows)),b_ub=bnd,bounds=bounds,method='highs')
        if not sol.success:break
        val=score(abs(spec).max(),mag,rb);accept=False
        for step in .5**np.arange(12):
            proposal=sol.x[:N]*step;sn=pure(s0+np.r_[0.,D@proposal[:K]]);cc=c+proposal[K:].reshape(-1,3)
            a,j,rn,yy=wsgrid.evaluate(cc,sn);rad=gb.budget(sn)
            if min(j)<=.0001 or min(rn)<=.12:continue
            ma=[smooth_motion(wsgrid.x,yy[1],w,s)[0] for w,s in zip(weights,(1,-1))]
            eb,jb,rb1,oo=fine.evaluate(cc,sn);ma2=[smooth_motion(fine.x,oo[1],w,s)[0] for w,s in zip(wf,(1,-1))]
            newval=score(abs(a).max(),ma,rad);tries.append([it,step,newval,abs(eb).max(),*ma,*rad])
            if newval<val-3e-6 and min(rad)>min(min(rb)-1e-6,r0+.00002) and min(jb)>.0001 and min(rb1)>.12 and abs(eb).max()<abs(E).max()+.04:
                sc,c=sn,cc;accept=True;break
        if not accept:break
        if warm:np.savez_compressed(out/'actual-physical-curvature-contact-addresses.npz',points=gb.points,physical=sc.c,material=c)
if __name__=='__main__':main()
