"""World position refinement. Place the verified R1806 source.py and NPZ in ../seed.
Select HIGHER_POWER as there. Two companion modules from R1802 in current directory.
"""
from pathlib import Path
import os,hashlib
folder=Path("../seed")
src=(folder/"source.py").read_bytes()
assert hashlib.sha256(src).hexdigest()=="329d92f8e6ead3808851532db4dd9d2b4a494a1a546fbcea6417f83c0c5f777d"
exec(src.decode().split("\nN=np.unique")[0].replace("return data,vec(hor[0],z[0])","return hor"))
path=folder/"full-polar-harmonics.npz"
assert hashlib.sha256(path.read_bytes()).hexdigest()==[
 "1eb71eadc0d1f2d53d8bab0d97cd2021e636ff0825d16ccaacf0003df19d26c2",
 "1de3eb2701c78f80bbe24fca5e92bafed4645ce56a16e8fce6ecbd98f6a08d5d",
 "2c3e378acca4b8f02a06ae4cbc8de69ddde7c678ba103d4c48477cca33696851",
 "9da5c69f69d7d29cf40b89d5f260cbcd81e6eda7e741a07c329a566dd8f0df9b"][i]
seed=np.load(path);delta=abs(seed["knots"]-knots).max()
print("KNOT_CHECK",delta,flush=True)
assert delta<1.e-13
knots=seed["knots"].copy();edges=knots[5:-5].copy()
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
from scipy.linalg import solveh_banded
P=3*dof
def init(t,w,dev):
    v=np.zeros((M,3,dof))
    if t in (0.,1.):return v
    v[:,2]=w
    R=dev.R;ind=R.y<=end
    h=dev.assess(t,w)
    z=dev.anti(column(R.raw[0][4]))
    dY=R.Y[0,...,0]+1j*R.Y[0,...,1]
    d=h-(1-2*t)*dY-eps*(1+1j)*z-R.r*((1+eps)*np.cos(R.q)+1j*np.sin(R.q))
    r=R.r[ind]
    C=np.linalg.lstsq(R.B[ind,0]*r**2,(d[ind]/r)@np.linalg.pinv(R.tr[0].T),rcond=1.e-13)[0]
    v[:,0]=C.real;v[:,1]=C.imag
    return v
def rows(count):
    return np.r_[np.concatenate([a+(b-a)*np.arange(count)/count for a,b in zip(edges,edges[1:])]),end]
class Graph(Ring):
    def __init__(self,y,nq,train=False):
        super().__init__(y,nq)
        r,p,h=map(column,self.raw[0][:3])
        a=np.array([3,3,2])
        self.rad=r**a,a*r**(a-1)*p,a*r**(a-1)*h+a*(a-1)*r**(a-2)*p*p
        self.nq=nq
        if train:
            self.L=kron(csr_matrix(self.B[:,:2].reshape(-1,M)),eye(P),format="csr")
            self.scale=3.e-5
    def set(self,t):
        super().set(t)
        self.ref=self.X+(1-2*t)*self.Y
        self.ref[...,2]=self.Z
    def xyz(self,v):
        a,b,c=[(H@v.reshape(M,P)).reshape(-1,3,dof) for H in self.B.transpose(1,0,2)]
        e,f,g=[x[...,None] for x in self.rad]
        a,b,c=e*a,f*a+e*b,g*a+2*f*b+e*c
        T,D,H=self.tr
        return self.ref+np.stack([T@a.transpose(0,2,1),T@b.transpose(0,2,1),D@a.transpose(0,2,1),
                         T@c.transpose(0,2,1),D@b.transpose(0,2,1),H@a.transpose(0,2,1)])
    def evaluate(self,v,jac=False,check=False):
        S=self.xyz(v);X,U,V,B,C,D=S
        E,F,G=self.g1,self.g2,self.g3
        e,f,g=dot(U,U),dot(U,V),dot(V,V)
        det=e*g-f*f
        normal=np.cross(V,U)/np.sqrt(det)[...,None]
        l,o,h=[dot(normal,x) for x in [B,C,D]]
        H=(g*l-2*f*o+e*h)/(2*det)
        K=(l*h-o*o)/det
        rootk=np.sqrt(np.maximum(0.,H**2-K)+1.e-20)
        curv=abs(H)+rootk
        A=(e-E)/E;O=(f-F)/np.sqrt(E*G);I=(g-G)/G
        if check:
            mx=np.maximum.reduce([abs(A),abs(O),abs(I)])
            d=(G*(e-E)+E*(g-G)-2*F*(f-F))/self.det/2.
            k0=((e-E)*(g-G)-(f-F)**2)/self.det
            op=abs(d)+np.sqrt(np.maximum(0,d*d-k0))
            u,v0=np.unravel_index(mx.argmax(),mx.shape)
            line=np.array([abs(x).max() for x in [A,O,I]]+[mx.max(),op.max(),curv.max(),self.y[u],self.q[v0],mx[0].max(),
              mx[self.y>=3.25].max(),mx[self.y>=5].max(),mx[self.y>=8.5].max(),normal[...,2].min()])
            return line,S[:,0],normal[0],np.stack([l[0],o[0],h[0]])
        res=np.stack([A,O,I],2).reshape(len(e),-1)
        ix,iq=np.where(curv>3.025)
        rc=self.scale*(curv[ix,iq]-3.025)
        loss=np.sum(res*res)+rc@rc
        if not jac:return loss,np.r_[res.ravel(),self.scale*np.maximum(curv.ravel()-3.025,0.)]
        T,T1,T2=self.tr
        a,b,c=self.rad
        def block(Z,Q):
            dY=Z*b[:,None,:];dQ=Q*a[:,None,:];dR=Z*a[:,None,:]
            return np.concatenate([(dY[...,None]*T[None,:,None]+dQ[...,None]*T1[None,:,None]).reshape(*E.shape,P),
                      (dR[...,None]*T[None,:,None]).reshape(*E.shape,P)],-1)
        div=np.sqrt(E*G)[...,None]
        J=np.stack([block(2*U/E[...,None],0.*V),block(V/div,U/div),block(0.*U,2*V/G[...,None])],2).reshape(len(E),-1,2*P)
        L=self.L;N=len(E);JT=J.transpose(0,2,1)
        if jac=="test":
            full=bsr_matrix((J,np.arange(N),np.arange(N+1)),shape=(N*res.shape[1],N*2*P))@L
        else:
            diag=bsr_matrix((JT@J,np.arange(N),np.arange(N+1)),shape=(N*2*P,N*2*P))
            rhs=L.T@((JT@res[...,None]).ravel())
            Hs=L.T@diag@L
        if len(ix):
            ind=(ix,iq)
            x,y,z,dh,dk,dt,u,w,rho=[x[ind][...,None] for x in (e,f,g,H,K,det,l,o,h)]
            rt=rootk[ind][:,None]
            A0=np.sign(dh)+dh/rt;B0=-.5/rt
            q0=(A0*dh+B0*dk)/dt
            E0=A0*rho/(2*dt)-z*q0
            F0=-A0*w/dt+2*y*q0
            G0=A0*u/(2*dt)-x*q0
            l0=(A0*z/2+B0*rho)/dt
            o0=(-A0*y-2*B0*w)/dt
            h0=(A0*x/2+B0*u)/dt
            vN=l0*B[ind]+o0*C[ind]+h0*D[ind]
            vy=dot(vN,U[ind])[:,None];vq=dot(vN,V[ind])[:,None]
            n0=normal[ind]
            p0=2*E0*U[ind]+F0*V[ind]-n0*((z*vy-y*vq)/dt)
            p1=F0*U[ind]+2*G0*V[ind]-n0*((x*vq-y*vy)/dt)
            p2=l0*n0;p3=o0*n0;p4=h0*n0
            a,b,c=[x[ix] for x in self.rad]
            def Z(U,V,B):return U[...,None]*T[iq,None]+V[...,None]*T1[iq,None]+B[...,None]*T2[iq,None]
            Jc=self.scale*np.stack([Z(p0*b+p2*c,p1*a+p3*b,p4*a),Z(p0*a+2*p2*b,p3*a,0*a),Z(p2*a,0*a,0*a)],1).reshape(len(ix),3*P)
            Lc=kron(csr_matrix(self.B[ix].reshape(-1,M)),eye(P),format="csr")
            nc=len(ix)
            C0=bsr_matrix((Jc[:,None,:],np.arange(nc),np.arange(nc+1)),shape=(nc,nc*3*P))@Lc
            if jac!="test":Hs+=C0.T@C0;rhs+=C0.T@rc
        if jac=="test":return full,C0 if len(ix) else None,ix*self.nq+iq
        return loss,rhs,Hs
def band(H):
    A=H.tocoo()
    lo=A.row>=A.col
    out=np.zeros((P*6,H.shape[0]))
    out[A.row[lo]-A.col[lo],A.col[lo]]=A.data[lo]
    return out
def act_test():
    small=Graph(np.array([2.,2.1,2.52,3.54,4.72,6.61]),46,True)
    small.set(.5)
    gen=np.random.default_rng(1810)
    v=gen.normal(size=(M,3,dof))*.009
    z=gen.normal(size=v.shape);z/=np.linalg.norm(z)
    J,C,idx=small.evaluate(v,"test")
    tau=2.e-7
    ad=(small.evaluate(v+tau*z)[1]-small.evaluate(v-tau*z)[1])/(2*tau)
    err=abs(ad[:J.shape[0]]-J@z.ravel()).max()
    ec=abs(ad[J.shape[0]+idx]-C@z.ravel()).max() if C is not None else 0.
    print("DERIVATIVE",i,err,len(idx),ec,flush=True)
    assert max(err,ec)<2.e-6
act_test()
fit=Graph(rows(4),na,True)
test=Graph(np.r_[rows(10),np.linspace(8.54,14.98,90)],176)
dev=Development(11,176)
states=[];readings=[];seams=[];normals=[];forms=[];history=[]
frames=[0,8,4,2,6,1,3,5,7]
for idx,frame in enumerate(frames):
    t=frame/8;fit.set(t);test.set(t)
    v=init(t,seed["states"][idx],dev)
    before=test.evaluate(v,check=True)[0]
    print("START",i,frame,*before,abs(v).max(),flush=True)
    lam=3.e-7
    step=-1
    if frame not in (0,8):
        for step in range(48):
            loss,rhs,Hs=fit.evaluate(v,True)
            H0=band(Hs)
            ini=H0[0].copy()
            diag=np.maximum(1.e-17,ini)
            for trial in range(15):
                H0[0]=ini+diag*lam
                try:dv=solveh_banded(H0,-rhs,lower=True,check_finite=False)
                except np.linalg.LinAlgError:lam*=5;continue
                dv/=max(1.,abs(dv).max()/.6)
                vn=v+dv.reshape(v.shape)
                new=fit.evaluate(vn)[0]
                rate=(loss-new)/max(1.e-32,-2*rhs@dv-dv@(Hs@dv))
                if rate>1.e-4:
                    lam=max(2.e-14,lam*(.25 if rate>.72 else 2.2 if rate<.27 else .98))
                    history.append([frame,step,loss,new,lam])
                    v=vn;break
                lam*=4
            else:break
            if loss-new<max(1.e-27,loss*3.e-11):break
    train=fit.evaluate(v,check=True)[0]
    vals,rim,nrm,ii=test.evaluate(v,check=True)
    row=np.r_[frame,step,abs(v).max(),before[3],train[3],vals]
    print("WORLD",i,*row,flush=True)
    states.append(v);seams.append(rim);forms.append(ii);normals.append(nrm);readings.append(row)
file="world-tilted-disk.npz"
np.savez_compressed(file,case=i,frames=frames,knots=knots,states=states,readings=readings,
                    seams=seams,forms=forms,normals=normals,history=history)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
