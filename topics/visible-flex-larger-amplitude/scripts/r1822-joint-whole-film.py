"""Joint whole time and metric fit on a centrally inverted C2 sphere.
Keep the R1814 source beside this file. HIGHER_POWER selects four new budgets.
No iterations of R1814 are repeated.
"""
from pathlib import Path
import os
letter=int(os.environ["HIGHER_POWER"])
os.environ["HIGHER_POWER"]=str(letter%2)
part=Path("r1814-whole-sphere.py").read_text().split("\nderivative_check()\n")[0]
exec(part)
# A new controlled spatial basis, with all time levels coupled.
j=6 if letter<2 else 8;dof=2*j+1;P=3*dof
nc=12 if letter<2 else 16
edges=np.r_[np.linspace(0,2,nc+1),2+6.5*np.expm1(1.62*np.linspace(0,1,17 if letter<2 else 23)[1:])/np.expm1(1.62)]
knots=np.r_[np.zeros(5),edges,np.repeat(end,5)]
M=len(knots)-9
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
length=edges[4]
orders=np.r_[0,np.arange(1,j+1),np.arange(1,j+1)];odd=orders%2==1
idx=np.arange(M*P).reshape(M,3,dof);a0=idx[0,:,0]
Q=eye(M*P,format="lil")
for k in range(3):
    for h in range(dof):
        x,y,z=idx[:3,k,h]
        if odd[h]:Q[y,y]=0;Q[y,x]=1.
        else:Q[x,x]=0;Q[z,z]=0;Q[z,y]=3.
Q=Q.tocsr()
nt=5 if letter<2 else 7
tkn=np.r_[np.zeros(3),np.linspace(0,1,nt-2),np.ones(3)]
tsp=BSpline(tkn,np.eye(nt),3)
clock=np.linspace(0,1,13 if letter<2 else 17)
W=tsp(clock)
pc=P*nt
from scipy.sparse import vstack
def lift(J,t):
    C=J.tocoo()
    cols=C.col[:,None]*nt+np.arange(nt)
    rows0=np.broadcast_to(C.row[:,None],cols.shape)
    values=C.data[:,None]*t
    sl=values!=0
    return csr_matrix((values[sl],(rows0[sl],cols[sl])),shape=(C.shape[0],M*pc))
class Coupled:
    def __init__(self,y,nq):
        self.R=Whole(y,nq,True)
        self.y=y;self.nq=nq
        self.radius=1.595
        self.rho=.320
        self.kscale=.035 if letter<2 else .070
        self.sscale=.15
        self.rscale=.5
        self.ref=[]
        for t in clock:self.ref.append(create(y,self.R.q,t))
    def evaluate(self,v,jac=False):
        R=self.R;v=v.reshape(M,P,nt)
        fields=[];penalties=[]
        if jac:
            hs=csr_matrix((M*pc,M*pc));rhs=np.zeros(M*pc)
            Kbar=np.zeros((len(self.y),3*self.nq,2*P*nt))
            Hloc=np.zeros((len(self.y),2*P,nt,2*P,nt))
            Jlocal=[]
        def accumulate(J,res):
            nonlocal hs,rhs
            hs+=J.T@J;rhs+=J.T@res
        E,F,G=R.g1,R.g2,R.g3
        for ti,t in enumerate(clock):
            R.set(t);R.ref=self.ref[ti]
            a=(v@W[ti]).reshape(M,3,dof)
            X,U,V,B,C,D=R.xyz(a)
            e,f,g=dot(U,U),dot(U,V),dot(V,V)
            det=e*g-f*f
            N=np.cross(V,U)/np.sqrt(det)[...,None]
            l,o,h=[dot(N,b) for b in [B,C,D]]
            H=(g*l-2*f*o+e*h)/(2*det);K=(l*h-o*o)/det
            sq=np.sqrt(np.maximum(0,H*H-K)+1.e-18)
            curv=abs(H)+sq
            T=np.array([1.,1.,.5])
            support=dot(N,(X-self.rho*N)*T)
            rad=np.sqrt(dot(X,X))
            residual=np.stack([(e-E)/E,(f-F)/np.sqrt(E*G),(g-G)/G],2).ravel()
            fields.append(residual)
            chord,Jc=R.length(a)
            penalties.append(np.array([chord]))
            if jac:accumulate(lift(csr_matrix(Jc[None]),W[ti]),np.array([chord]))
            ac=curv>3.08;asp=support<.003;ar=rad>self.radius
            pm=np.stack([self.kscale*np.maximum(curv-3.08,0),
                         self.sscale*np.minimum(support-.003,0),
                         self.rscale*np.maximum(rad-self.radius,0)],2).ravel()
            penalties.append(pm)
            if not jac:continue
            tt=R.tr;radial=R.rad
            def locate(six):
                p0,p1,p2,p3,p4=six
                a,b,c=radial
                a,b,c=[z[:,None,:,None] for z in [a,b,c]]
                T0,T1,T2=[z[None,:,None,:] for z in tt]
                p0,p1,p2,p3,p4=[z[...,None] for z in [p0,p1,p2,p3,p4]]
                z0=(p0*b+p2*c)*T0+(p1*a+p3*b)*T1+p4*a*T2
                z1=(p0*a+2*p2*b)*T0+(p3*a)*T1
                z2=(p2*a)*T0
                return np.concatenate([z0.reshape(len(E),self.nq,P),z1.reshape(len(E),self.nq,P),z2.reshape(len(E),self.nq,P)],-1)
            z=0*U
            J0=np.stack([locate([2*U/E[...,None],z,z,z,z]),locate([V/np.sqrt(E*G)[...,None],U/np.sqrt(E*G)[...,None],z,z,z]),locate([z,2*V/G[...,None],z,z,z])],2).reshape(len(E),-1,3*P)
            J0=J0[:,:,:2*P]
            Jlocal.append(J0)
            H0=J0.transpose(0,2,1)@J0
            Kbar+=(J0[...,None]*W[ti]).reshape(Kbar.shape)/len(clock)
            for at in range(nt):
                for bt in range(nt):Hloc[:,:,at,:,bt]+=H0*(W[ti,at]*W[ti,bt])
            L=R.maps(np.arange(len(E)),3)
            a=H/ sq+np.sign(H);b=-.5/sq
            c=(a*H+b*K)/det
            pE=a*h/(2*det)-g*c
            pF=-a*o/det+2*f*c
            pG=a*l/(2*det)-e*c
            pl=(a*g/2+b*h)/det
            po=(-a*f-2*b*o)/det
            ph=(a*e/2+b*l)/det
            Z=pl[...,None]*B+po[...,None]*C+ph[...,None]*D
            vy,vq=dot(Z,U),dot(Z,V)
            pu=2*pE[...,None]*U+pF[...,None]*V-N*((g*vy-f*vq)/det)[...,None]
            pv=pF[...,None]*U+2*pG[...,None]*V-N*((e*vq-f*vy)/det)[...,None]
            Jk=locate([pu,pv,pl[...,None]*N,po[...,None]*N,ph[...,None]*N])
            Z=(X-2*self.rho*N)*T
            vy,vq=dot(Z,U),dot(Z,V)
            pu=-N*((g*vy-f*vq)/det)[...,None]
            pv=-N*((e*vq-f*vy)/det)[...,None]
            Js=locate([pu,pv,z,z,z])
            # The position part is added directly to the spline value block.
            a0r=radial[0][:,None,:,None]*tt[0][None,:,None,:]
            extra=((N*T)[...,None]*a0r).reshape(len(E),self.nq,P)
            Js[:,:,:P]+=extra
            Jr=np.zeros_like(Js)
            Jr[:,:,:P]=((X/rad[...,None])[...,None]*a0r).reshape(len(E),self.nq,P)
            Jp=np.stack([self.kscale*ac[...,None]*Jk,self.sscale*asp[...,None]*Js,
                         self.rscale*ar[...,None]*Jr],2).reshape(len(E),-1,3*P)
            JP=bsr_matrix((Jp,np.arange(len(E)),np.arange(len(E)+1)),shape=(len(pm),len(E)*3*P))@L
            # Value derivatives of the separate pole translation do not occur in L.
            add=np.zeros((len(E),self.nq,3,3))
            add[:,:,1]=self.sscale*asp[...,None]*(N*T)*R.H[0,:,None,None]
            add[:,:,2]=self.rscale*ar[...,None]*(X/rad[...,None])*R.H[0,:,None,None]
            rr=np.broadcast_to(np.arange(len(pm))[:,None],(len(pm),3))
            cc=np.broadcast_to(np.arange(3)[None]*dof,(len(pm),3))
            add=add.reshape(-1,3)
            ix=add!=0
            JP+=csr_matrix((add[ix],(rr[ix],cc[ix])),shape=JP.shape)
            active=np.flatnonzero(pm)
            if len(active):accumulate(lift(JP.tocsr()[active],W[ti]),pm[active])
        fields=np.array(fields)
        mean=fields.mean(0)
        eq=(fields-mean).ravel()
        res=np.concatenate([eq,*penalties])
        if not jac:return res@res
        nx=len(E);z=2*P*nt
        Hloc=Hloc.reshape(nx,z,z)
        Hloc-=len(clock)*(Kbar.transpose(0,2,1)@Kbar)
        L2=kron(R.maps(np.arange(nx),2),eye(nt),format="csr")
        HM=bsr_matrix((Hloc,np.arange(nx),np.arange(nx+1)),shape=(nx*z,nx*z))
        hs+=L2.T@HM@L2
        grad=np.zeros((nx,2*P,nt))
        for ti in range(len(clock)):
            r0=(fields[ti]-mean).reshape(nx,-1,1)
            g0=(Jlocal[ti].transpose(0,2,1)@r0)[...,0]
            grad+=g0[...,None]*W[ti]
        rhs+=L2.T@grad.ravel()
        return res@res,rhs,hs.tocsc()

def actual(v,y,nq,times):
    R=Whole(y,nq,False)
    v=v.reshape(M,P,nt)
    def f(t):
        R.set(t)
        return R.xyz((v@tsp(t)).reshape(M,3,dof))
    P0=f(0.)
    e0,f0,g0=dot(P0[1],P0[1]),dot(P0[1],P0[2]),dot(P0[2],P0[2])
    d0=e0*g0-f0*f0
    output=[]
    for t in times:
        Z=f(t);X,U,V,B,C,D=Z
        e,ff,g=dot(U,U),dot(U,V),dot(V,V)
        det=e*g-ff*ff
        nn=np.cross(V,U)/np.sqrt(det)[...,None]
        l,o,h=[dot(nn,b) for b in [B,C,D]]
        H=(g*l-2*ff*o+e*h)/(2*det);K=(l*h-o*o)/det
        cv=abs(H)+np.sqrt(np.maximum(0,H*H-K)+1.e-18)
        A,O,I=(e-e0)/e0,(ff-f0)/np.sqrt(e0*g0),(g-g0)/g0
        ad=np.maximum.reduce([abs(A),abs(O),abs(I)])
        J=np.unravel_index(ad.argmax(),ad.shape)
        drift=(g0*(e-e0)+e0*(g-g0)-2*f0*(ff-f0))/d0/2
        nd=((e-e0)*(g-g0)-(ff-f0)**2)/d0
        op=abs(drift)+np.sqrt(np.maximum(0,drift*drift-nd))
        support=dot(nn,(X-.32*nn)*np.array([1.,1.,.5]))
        radius=np.sqrt(dot(X,X)).max()
        mismatch=np.max(abs(Z[:,0]+np.array([1,-1,1,1,-1,1])[:,None,None]*np.roll(Z[:,0],nq//2,axis=1)))
        a=(v@tsp(t)).reshape(M,3,dof);chord,_=R.length(a)
        row=np.r_[t,abs(A).max(),abs(O).max(),abs(I).max(),op.max(),y[J[0]],R.q[J[1]],
                  cv.max(),support.min(),radius,det.min(),chord/12,R.target+chord/12,mismatch]
        output.append(row)
    return np.array(output)
def positive_band(H):
    H=H.tocoo()
    idx=H.row>=H.col
    size=int((H.row[idx]-H.col[idx]).max())+1
    A=np.zeros((size,H.shape[0]))
    A[H.row[idx]-H.col[idx],H.col[idx]]=H.data[idx]
    return A
def test_derivative():
    grid=np.array([0.,.11,.28,.63,1.17,1.8,2.3,3.5,5.2])
    f=Coupled(grid,32)
    gen=np.random.default_rng(1818)
    v=gen.normal(size=(M,P,nt))*.00013
    u=gen.normal(size=v.shape);u/=np.linalg.norm(u)
    loss,g,H=f.evaluate(v,True)
    tau=1.e-7
    a=(f.evaluate(v+tau*u)-f.evaluate(v-tau*u))/(2*tau)
    b=2*u.ravel()@g
    error=abs(a-b)
    print("DERIVATIVE",letter,a,b,error,flush=True)
    assert error<3.e-5*max(1.,abs(b))
test_derivative()
fit=Coupled(rows(3),44 if letter<2 else 60)
v=np.zeros((M,P,nt))
history=[]
lam=.004
budget=45 if letter<2 else 56
for step in range(budget):
    loss,grad,H=fit.evaluate(v,True)
    a=positive_band(H)
    diag=np.maximum(a[0],1.e-13);initial=a[0].copy()
    for trial in range(14):
        a[0]=initial+lam*diag
        try:dv=solveh_banded(a,-grad,lower=True,check_finite=False)
        except np.linalg.LinAlgError:lam*=5;continue
        dv/=max(1.,abs(dv).max()/1.8)
        vn=v+dv.reshape(v.shape)
        new=fit.evaluate(vn)
        rate=(loss-new)/max(1.e-30,-2*grad@dv-dv@(H@dv))
        if rate>1.e-4:
            history.append([step,loss,new,lam,abs(dv).max()])
            v=vn;lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:break
    if step%7==0:print("PROGRESS",letter,step,loss,new,lam,flush=True)
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(49)*np.pi/48))/2
grid=actual(v,testy,160,times)
for row in grid:print("FILM",letter,*row,flush=True)
file="joint-intrinsic-film.npz"
np.savez_compressed(file,case=letter,knots=knots,tknots=tkn,controls=v,history=history,readings=grid,y=testy,times=times)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
