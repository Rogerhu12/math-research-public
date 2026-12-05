"""Exchange the exact two-sided center curvature, outer height, principal stretch, area and both ordered ball contacts."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_repair_the_true_center_acceleration_after_the_donor_grafts_with_two_exact_zero_moments_at_every_normal_longitude as old

class Space:
    def __init__(self,br):
        self.lo=br.B.z0+br.widths[0]*.14;self.hi=br.B.z1-br.widths[1]*.14
        self.span=self.hi-self.lo
        t=np.r_[np.zeros(6),[.006,.018,.038,.07,.115,.165,.22,.30,.39,.49,.59,.68,.755,.82,.88,.927,.959,.98,.992],np.ones(6)]
        self.B=BSpline(t,np.eye(len(t)-6),5);self.m=2*np.arange(9)
        self.size=(len(t)-12)*len(self.m)
    def rows(self,z,a):
        s=(z-self.lo)/self.span;ok=(s>0)&(s<1);s=np.clip(s,0.,1.)
        R=[self.B(s,nu=j)[:,3:-3]*ok[:,None]/self.span**j for j in range(3)]
        c=np.cos(a[:,None]*self.m);s=-self.m*np.sin(a[:,None]*self.m)
        def product(r,b):
            return sparse.csr_matrix((r[:,:,None]*b[:,None,:]).reshape(len(a),self.size))
        return [product(r,b) for r,b in ((R[0],c),(R[1],c),(R[2],c),(R[0],s),(R[1],s),(R[0],c*(1-self.m*self.m)))]
    def evaluate(self,z,a,coef):
        s=(z-self.lo)/self.span;inside=(s>0)&(s<1);s=np.clip(s,0.,1.)
        R=[(self.B(s,nu=j)[:,3:-3]@coef.reshape(-1,len(self.m)))*(inside[:,None]/self.span**j) for j in range(3)]
        c=np.cos(a[:,None]*self.m);s=-self.m*np.sin(a[:,None]*self.m)
        return np.stack([np.sum(r*f,axis=1) for r,f in ((R[0],c),(R[1],c),(R[2],c),(R[0],s),(R[1],s),(R[0],c*(1-self.m*self.m)))])

def select(z,a,v,n=64):
    """Keep independent witnesses of every radial/angular region as well as the global maxima."""
    iz=np.minimum(9,((z-z.min())/max(np.ptp(z),1e-10)*10).astype(int))
    ia=np.minimum(7,(np.mod(a,np.pi/2+.00000001)*16/np.pi).astype(int))
    groups=iz*8+ia;order=np.lexsort((-v,groups))
    ix=np.r_[True,np.diff(groups[order])!=0]
    return np.unique(np.r_[order[ix],np.argpartition(v,-min(n,len(v)))[-min(n,len(v)):]])

def geometry(H,al,r0):
    a=np.hypot(1.,H[1]);b=H[4];rho=H[5];turn=H[2]/a**3
    exact=turn-al*(1+b*b/(a**3*(1/a+al*rho)))
    return exact,turn,rho

def direction(br,z,ang,H,f,ref,hard,r,passes):
    P=Space(br);size=P.size;k=size+18;r0=br.r;al=1/(r+r0)
    D=P.rows(z,ang);W,x,u=f['W'],f['x'],f['u']
    phys,_,_=old.material_rows(W,P,r0);lab,_=old.geom.labels.var.angular_material(W,x,u)
    both=np.concatenate([phys,lab],axis=-1)
    dG=old.geom.labels.var.physical_gram(W,both);g=f['G'].reshape(-1,2,2);g0=ref.reshape(-1,2,2)
    B=np.linalg.inv(np.linalg.cholesky(g0));ev,O=np.linalg.eigh(B@g@B.transpose(0,2,1));V=B.transpose(0,2,1)@O
    metric=np.log(ev);dm=np.einsum('nip,nijd,njp->npd',V,dG,V,optimize=True)/ev[:,:,None]
    balls,_=old.geom.ordered(W,both,hard,r);sb=old.signed_ball_targets(W,hard,r)
    P0=W[1:3].reshape(2,-1,3);normal=np.cross(P0[0],P0[1]);mag=np.linalg.norm(normal,axis=1);normal/=mag[:,None]
    Dtan=phys[1:3].transpose(0,1,3,2)
    da=np.einsum('ni,nki->nk',normal,np.cross(Dtan[0],P0[1,:,None])+np.cross(P0[0,:,None],Dtan[1]))
    G0=np.sqrt(np.linalg.det(g0)).reshape(x.shape)
    integ=lambda w:np.trapezoid(np.mean(w,axis=1),x[:,0],axis=0)
    A0=integ(G0);area=integ(mag.reshape(x.shape))/A0
    darea=np.r_[integ(da.reshape(*x.shape,size))/A0,np.zeros(18)]
    coef=np.zeros(k);trace=[];active=[set() for _ in range(5)]
    def quality(v):
        A=H+np.stack([a@v[:size] for a in D]);exc,turn,rho=geometry(A,al,r0)
        bc=np.max(balls@v-sb);stretch=np.max(abs(metric+np.einsum('npd,d->np',dm,v)))
        return (4*max(0.,float(exc.max()))+.8*max(0.,float(bc))+stretch+
                3*abs(area-1+darea@v)+400*max(0.,float(.0006-rho.min()))+40*max(0.,float(r0*turn.max()-.97)))
    for it in range(passes):
        A=H+np.stack([d@coef[:size] for d in D]);ex,turn,rho=geometry(A,al,r0)
        metrics=[ex,turn,-rho,abs(A[0]-H[0]),abs(A[1]-H[1])]
        for ids,metric0 in zip(active,metrics):ids.update(select(z,ang,metric0))
        G=[];rhs=[]
        def put(M,b,sl=-1):
            M=sparse.csr_matrix(M);n=M.shape[0]
            if M.shape[1]==size:M=sparse.hstack((M,sparse.csr_matrix((n,18))))
            E=np.zeros((n,5))
            if sl>=0:E[:,sl]=-1
            G.append(sparse.hstack((M,sparse.csr_matrix(E)),format='csr'));rhs.append(np.broadcast_to(b,(n,)))
        ids=np.array(sorted(active[0]|active[1]|active[2]));a=np.hypot(1.,A[1,ids]);y=np.clip(A[4,ids]/(1/a+al*A[5,ids]),-5.9,5.9)
        # For |y|<=5.9, f(p)=a^3-y^2/a is convex on R. Its tangent and the supporting
        # square 2 y b - y^2(1/a+alpha rho) bound the complete finite step from below.
        fp=3*A[1,ids]*a+y*y*A[1,ids]/a**3
        lhs=D[2][ids]-al*(sparse.diags(fp)@D[1][ids]+sparse.diags(2*y)@D[4][ids]-al*sparse.diags(y*y)@D[5][ids])
        const=al*(a**3-y*y/a+fp*(H[1,ids]-A[1,ids])+2*y*H[4,ids]-al*y*y*H[5,ids])-H[2,ids]
        put(sparse.diags(1/a**3)@lhs,const/a**3,0)
        t0=.97/r0;fp=3*A[1,ids]*a
        put(D[2][ids]-t0*sparse.diags(fp)@D[1][ids],t0*(a**3+fp*(H[1,ids]-A[1,ids]))-H[2,ids])
        put(-D[5][ids],H[5,ids]-.0007)
        ids=np.array(sorted(set.union(*active)))
        for sign in [-1.,1.]:
            for d,cap in [(0,.041),(1,.21),(3,.07)]:
                put(sign*D[d][ids],cap)
        wall=np.sqrt(np.maximum(.001,(1.4985+.28*br.body.t-r0)**2-z[ids]**2))
        put(D[0][ids],np.maximum(0.,wall-H[0,ids]))
        put(balls,sb+.000001,1)
        for sg in (-1.,1.):
            v0=sg*metric.ravel();gg=sg*dm.reshape(-1,k)
            jj=np.argsort(v0+gg@coef)[-170:];put(gg[jj],-v0[jj],2)
            put(sg*darea,sg*(1-area),3)
            put(sg*sparse.eye(size),np.zeros(size),4)
        opt=linprog(np.r_[np.zeros(k),4.,.8,1.,3.,.035],A_ub=sparse.vstack(G,format='csr'),b_ub=np.concatenate(rhs),
             bounds=[(-.052,.052)]*size+[(-.0017,.0017)]*18+[(0.,None)]*5,method='highs-ipm')
        if not opt.success:trace.append(dict(issue=opt.message));break
        new=opt.x[:k];oldval=quality(coef)
        values=[(quality(coef+c*(new-coef)),c) for c in (.14,.32,.60,.84,1.)]
        val,c=min(values)
        # Price every violation of the candidate found between the current rows, even on rejection.
        V=H+np.stack([d@new[:size] for d in D]);ee,tt,rr=geometry(V,al,r0)
        for ids,metric0 in zip(active,(ee,tt,-rr,abs(V[0]-H[0]),abs(V[1]-H[1]))):ids.update(select(z,ang,metric0))
        if val<oldval:coef+=c*(new-coef)
        trace.append(dict(iteration=it,cuts=sum(m.shape[0] for m in G),linear_slacks=opt.x[-5:].tolist(),
            accepted_fraction=c if val<oldval else 0.,new_merit=min(oldval,val),old_merit=oldval))
    return coef,trace
