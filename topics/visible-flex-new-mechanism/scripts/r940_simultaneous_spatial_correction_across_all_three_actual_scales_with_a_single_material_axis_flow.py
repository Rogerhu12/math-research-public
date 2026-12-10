"""Free planar curvature, signed intrinsic curvature profile, full physical shoulder.
Use material angle phi on the entire quarter, not normal angle."""
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse as sp
from scipy.special import betainc
from scipy.sparse.linalg import splu
from pathlib import Path
import sys, json, hashlib, time
from r940_solve_the_424_disk_in_cartesian_positions_with_common_closed_pole_and_positive_density import Layer, outer, samples, pairs, dot, length, mul, out, dens, solve, radial
pi=np.pi
class Waist:
    def __init__(self,cfg):
        z=np.asarray(cfg["turn_knots"]);cut=z[-1];m=len(z)-1
        # Cubic density on [0,cut], constant thereafter. First two controls
        # identical, last three set to zero above the constant background.
        W=np.vstack([np.eye(m-1)[0],np.eye(m-1),np.zeros((3,m-1))])
        self.bs=BSpline(np.r_[[0.]*3,z,[cut]*3],W,3)
        self.cut=cut;self.z=z;self.A=self.bs.antiderivative()
        self.full=self.A(cut);self.d0=np.array(cfg['turn_guess'])
        assert len(self.full)==len(self.d0)
    def fields(self,t):
        end=np.minimum(t,self.cut)
        return (self.A(end)-t[:,None]*self.full/(pi/2),
                self.bs(end)-self.full/(pi/2))

class Arc:
    def __init__(self,obj,a):
        z=np.unique(np.r_[0.,obj.z,a,pi/2]);v,w=np.polynomial.legendre.leggauss(10)
        self.tp=(z[:-1,None]+np.diff(z)[:,None]*(1+v)/2).ravel()
        self.mass=np.diff(z)[:,None]*w/2
        self.j=np.searchsorted(z,a);self.D=obj.fields(self.tp)[0]
        self.Da,self.Dd=obj.fields(a);self.a=a;self.obj=obj
    def curve(self,d):
        th=self.tp+self.D@d;sn=np.sin(th);cs=np.cos(th)
        # primitive and its full derivative in the free turn coordinates
        F=np.column_stack([sn,cs,cs[:,None]*self.D,-sn[:,None]*self.D])
        quad=np.einsum("ij,ijk->ik",self.mass,F.reshape(*self.mass.shape,-1))
        E=np.vstack([np.zeros(F.shape[1]),np.cumsum(quad,axis=0)])
        n=len(d);B=E[self.j];stop=E[-1]
        w=stop[0]-stop[1]
        if not .63<w<1.2:raise ValueError("poor amplitude")
        C=.8845/w;dd=-(stop[2:2+n]-stop[2+n:])/w
        c0=1-self.obj.full@d/(pi/2);kt=np.r_[c0,c0+d]/C
        if max(abs(kt))>5.3:raise ValueError("not a thick convex waist")
        x=stop[0]-B[:,0];y=B[:,1]
        dx=stop[2:2+n]-B[:,2:2+n];dy=B[:,2+n:]
        q=self.a+self.Da@d;t=1+self.Dd@d
        a=np.cos(q);b=np.sin(q);dc=-b[:,None]*self.Da;ds=a[:,None]*self.Da
        vv=[(x,dx,y,dy),(-b,-ds,a,dc),
            (-t*a,-t[:,None]*dc-a[:,None]*self.Dd,-t*b,-t[:,None]*ds-b[:,None]*self.Dd)]

        Y=C*np.array([np.column_stack([X,Y]) for X,_,Y,_ in vv])
        dY=C*np.array([np.stack([dX,dY],axis=1) for _,dX,_,dY in vv])+Y[:,:,:,None]*dd
        return C,dd*C,Y,dY,dict(intercepts=(stop[:2]*C).tolist(),max_k=float(kt.max()),
            min_k=float(kt.min()),weak_curvature=float(c0/C),spare=C*(pi/4-self.obj.cut))
class Orbit:
    def __init__(self,cfg):
        # Pole and mouth are clamped through second derivatives. Interior curvature can have either sign.
        e=np.linspace(0.,1.,cfg['nj']+1);self.B=BSpline(np.r_[[0.]*5,e,[1.]*5],np.eye(cfg['nj']+5)[:,3:-3],5)
        self.waist=Waist(cfg);self.end=4+cfg['nj']-1
        self.start=np.r_[cfg['pole'],cfg['L'],np.zeros(self.end-4),self.waist.d0]
    def values(self,y,x,M,C,dc):
        L=x[3];dL=np.eye(1,len(x),3).ravel()
        if not 1.28<L<3.2:raise ValueError("meridian")
        A,B,Z=outer(y,3,0)
        u=A[:,0];v=y-A[:,0]-B[:,0]
        J=C*u+L*v+M@x[4:self.end]
        if (J/y).min()<.46:raise ValueError("axis")
        Jx=np.column_stack([np.zeros((len(y),3)),v,M,u[:,None]*dc])
        return L,J,dL/L,Jx/J[:,None]

def base(y,nphi,z):
    F=np.zeros((6,len(y)*nphi,3,5));outer0=[]
    for k,(dr,da) in enumerate(pairs):
        W,U,Z=[h[:,0] for h in outer(y,3,dr)]
        outer0.append(W)
        if not da:
            F[k,:,2,0]=np.repeat(z*W,nphi)
            F[k,:,2,1]=-np.repeat(U,nphi)
            F[k,:,2,2]=np.repeat(float(dr==0)-W,nphi)
    return F,outer0

class Family:
    def __init__(self,layers):
        self.all=layers
        self.sizes=np.sum(np.array([b.sizes for b in layers]),axis=0).tolist()
        self.coef=self.pack()
    def pack(self):
        a=[np.split(b.coef,np.cumsum(b.sizes)[:2]) for b in self.all]
        return np.concatenate([col for group in zip(*a) for col in group])
    def ops(self,y,a):
        operators=[b.ops(y,a) for b in self.all]
        return [[sp.hstack([L[k][i] for L in operators],format='csr') for i in range(3)] for k in range(6)]
    def jets(self,ops,v):return Layer.jets(self,ops,v)
    def unpack(self,v):
        blocks=np.split(v,np.cumsum(self.sizes)[:2])
        cols=[np.split(c,np.cumsum([b.sizes[i] for b in self.all])[:-1]) for i,c in enumerate(blocks)]
        for i,b in enumerate(self.all):b.coef=np.concatenate([s[i] for s in cols])
class Grid:
    def __init__(self,cfg,rho,layers,y,a):
        self.M=rho.B(y);self.rho=rho;self.y=y;self.a=a;self.cfg=cfg
        self.C,self.W=base(y,len(a),cfg['halfdepth']);self.layer=layers[-1]
        self.arc=Arc(rho.waist,a)
        for i,(dr,da) in enumerate(pairs):
            W,U,Z=[h[:,0,None] for h in outer(y,3,dr)]
            t=y[:,None];t1=(t if dr==0 else float(dr==1))-W-U
            t2=(.5*t*t if dr==0 else t if dr==1 else 1)-.5*W-U-Z
            self.C[i,:,0,1]=(t1*np.cos(a+da*pi/2)).ravel()
            self.C[i,:,1,1]=(t1*np.sin(a+da*pi/2)).ravel()
            cs=2**da*np.cos(2*a+da*pi/2)
            self.C[i,:,2,3]=(-.5*t2*(float(da==0)+cs)).ravel()
            self.C[i,:,2,4]=(-.5*t2*(float(da==0)-cs)).ravel()
        self.fixed=np.zeros(self.C.shape[:-1])
        for b in layers[:-1]:
            self.fixed+=b.jets(b.ops(y,a))
        self.ops=self.layer.ops(y,a)
        self.nu=len(rho.start)
    def eval(self,x,jac=False,detail=False):
        h,cx,cy=x[:3];end=self.rho.end
        Cb,dc,Y,dY,meta=self.arc.curve(x[end:self.nu])
        L,J,dL,dJ=self.rho.values(self.y,x[:self.nu],self.M,Cb,dc)
        J=J.repeat(len(self.a));dJ=dJ.repeat(len(self.a),axis=0)
        basis=np.r_[1,L,h,cx,cy]
        comb=np.zeros((5,self.nu));comb[1,3]=1;comb[2:,:3]=np.eye(3)
        jets=self.C@basis+self.fixed+self.layer.jets(self.ops,x[self.nu:])
        for i,(dr,da) in enumerate(pairs):
            jets[i,:,:2]+=(self.W[i][:,None,None]*Y[da]).reshape(-1,2)
        X,S,T,P,Q,Z=jets
        U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
        cr=np.cross(U,V);area=length(cr)
        if area.min()<1e-7:raise ValueError('singular')
        N=cr/area[:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
        b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
        r=self.cfg['R'];axis=np.asarray(self.cfg['flow_axis'])
        rad=length(X);flow=dot(N*axis,X-r*N)
        outv=[];blocks=[]
        def add(value,deriv,idx=None,scale=1.):
            if idx is None:idx=slice(None)
            g=value[idx]*scale
            if not len(g):return
            outv.append(g)
            if not jac:return
            # Partials w.r.t. X,U,V,A,B,C,N. Missing slots are identically zero.
            grad=deriv(idx)
            if 6 in grad:
                d=grad.pop(6);n=N[idx];q=(d-mul(dot(d,n),n))/area[idx,None]
                grad[1]=grad.get(1,0)+np.cross(V[idx],q)
                grad[2]=grad.get(2,0)+np.cross(q,U[idx])

            dd=np.zeros((len(g),5));curve=np.zeros((len(g),len(dc)));col=[None]*3
            logL=np.zeros(len(g));logJ=logL.copy()
            for t,z in grad.items():
                a,b=pairs[t]
                zz=z/((L**a)*(J[idx,None]**b))
                df=dot(zz,jets[t,idx])
                logL-=a*df;logJ-=b*df
                dd+=np.einsum('ik,ikj->ij',zz,self.C[t,idx])
                iy,ia=pairs[t]
                kk=np.arange(len(X))[idx]
                curve+=np.einsum('il,ilk->ik',zz[:,:2],dY[ia,kk%len(self.a)])*self.W[t][kk//len(self.a),None]
                for l in range(3):
                    tmp=self.ops[t][l][idx].multiply(zz[:,l,None]).tocsr()
                    col[l]=tmp if col[l] is None else col[l]+tmp
            dense=dd@comb+logL[:,None]*dL+logJ[:,None]*dJ[idx]
            dense[:,end:]+=curve
            blocks.append(sp.hstack([sp.csr_matrix(dense),*col],format='csr')*scale)

        add(E-1,lambda i:{1:2*U[i]})
        add(F,lambda i:{1:V[i],2:U[i]},scale=np.sqrt(2.))
        add(G-1,lambda i:{2:2*V[i]})
        focus,convex,flowweight,sizeweight=self.cfg['gate']
        add(flow-.004,lambda i:{0:N[i]*axis,6:(X[i]-2*r*N[i])*axis},flow<.004,flowweight)
        add(rad-1.469,lambda i:{0:X[i]/rad[i,None]},rad>1.469,sizeweight)

        for alpha,beta,margin,weight in [(1.,-r,.015,focus),(1.,r,.015,focus),(0.,r,0.,convex)]:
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
            if weight:add(low-margin,mineig,low<margin,weight)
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
            add(val-cap,active,val>cap,wg)
        dw=-self.rho.waist.full/(pi/2)
        kvec=(1+dw@x[end:self.nu]+np.r_[0.,x[end:self.nu]])/Cb
        kder=(dw+np.vstack([np.zeros(len(dc)),np.eye(len(dc))])-kvec[:,None]*dc)/Cb
        scale=np.sqrt(len(X))*.25
        outv.append(scale*(np.maximum(kvec-3.295,0.)+np.minimum(kvec+3.295,0.)))
        if jac:
            dk=scale*kder*((kvec>3.295)|(kvec< -3.295))[:,None]
            blocks.append(sp.hstack([sp.csr_matrix((len(kvec),end)),sp.csr_matrix(dk),sp.csr_matrix((len(kvec),len(x)-self.nu))],format="csr"))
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
        flow_candidates=[]
        for aa in self.cfg['flow_grid']:
            w=dot(N*np.asarray(aa),X-r*N)
            flow_candidates.append((float(w.min()),aa))
        opt=max(flow_candidates,key=lambda a:a[0])
        return dict(better_axis=opt,n=len(J),L=float(L),H=float(h),Cx=float(cx),Cy=float(cy),
            pole_focal=float(r*max(abs(cx),abs(cy))/L**2),
            spec=peak(spec),rms=float(np.mean(spec**2)**.5),
            cost=float(np.dot(f,f)/len(J)),area=float(area.min()),radius=float(rad.max()),
            mixed=float(abs(F).max()),flow=float(flow.min()),focal=peak(r*(abs(mu)+dev)),
            smallest=float(np.min(mu-dev)),waist=meta,Cb=Cb,profile=x[4:end].tolist())



def main():
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    old=np.load(cfg['input']);rho=Orbit(cfg)
    a=np.linspace(0,pi/2,1025)
    kn=1+rho.waist.fields(a)[1]@rho.waist.d0
    rows=np.zeros((4096,2));rows[:1025,0]=kn
    layers=[];records=[];saved={}
    for level,(nr,na,_) in enumerate(cfg['grids']):
        b=Layer(rows,nr,na);layers.append(b)
        assert np.array_equal(b.r,old[f'radial{level}']) and np.array_equal(b.a,old[f'angular{level}'])
        b.coef=old[f'level{level}'][len(rho.start):].copy()
    family=Family(layers);x=np.r_[old['level2'][:len(rho.start)],family.coef]

    ry=np.unique(np.r_[samples(b.r,[.19,.5,.82],False),np.concatenate([o.r[1:-1] for o in layers]),[.03285567468687529,.05159647064609589,.6809862154476064,.8239675554259674]])
    aa=np.unique(np.r_[samples(b.a,[.22,.67],True),np.concatenate([o.a[1:-1] for o in layers]),[1.4560837825427235,.7331250725078358,.6682958752807624]])
    ytest=samples(b.r,[.012,.134,.386,.604,.915,.996],False)
    atest=samples(b.a,[.017,.286,.469,.759,.978],True)
    for phase,phasecfg in enumerate(cfg['schedule']):
        cfg.update(phasecfg)
        obj=Grid(cfg,rho,[family],ry,aa)
        if not phase:
            probe=obj.eval(x,detail=True);out(initial=probe)
            # Use the best single diagonal flow from the bank, then solve
            # for real positions against this one fixed choice across the disk.
            cfg['flow_axis']=probe['better_axis'][1]
        x,hist=solve(obj,x,cfg['iterations'],cfg['eta'])
        family.unpack(x[obj.nu:])
        assert np.allclose(family.pack(),x[obj.nu:],rtol=0.,atol=0.)
        train=obj.eval(x,detail=True);del obj
        test=Grid(cfg,rho,[family],ytest,atest)
        independent=test.eval(x,detail=True);del test
        record=dict(phase=phase,steps=len(hist),axis=cfg["flow_axis"],train=train,independent=independent,seconds=time.monotonic()-start)
        out(**record);records.append(record)
        saved[f'steps{phase}']=np.asarray(hist)
        for j,g in enumerate(layers):
            saved.update({f'level{j}':np.r_[x[:len(rho.start)],g.coef],f'radial{j}':g.r,f'angular{j}':g.a})

        path=dest/f"whole-waist-phase-{phase}.npz"
        np.savez_compressed(path,**saved)
        print("ARRAY_HASH",hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
        (dest/'full-joint.json').write_text(json.dumps(dict(records=records,settings=cfg),indent=2))
if __name__=='__main__':main()
