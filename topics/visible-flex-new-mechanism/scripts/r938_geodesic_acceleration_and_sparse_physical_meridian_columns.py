"""Exact spatial linearizations on both angular/radial surface grids in a local Cartesian spline space."""
import numpy as np
from functools import lru_cache
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix,vstack,eye
from scipy.sparse.linalg import lsmr
from scipy.optimize import linprog
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import EDGE,END,FLAT,SIX,material
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import PHASES,rotate
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as original

KNOT=(.04,.10,.20,.36,.58,.82,1.12,1.42,1.63,1.90,2.17,2.44,2.72,2.99,3.23,3.45,3.60,3.70)
FREQ=6
SCALARS=len(KNOT)*(1+2*FREQ)
N=SCALARS*3
def scalar(s,p):
    k=np.r_[np.repeat(EDGE,6),KNOT,np.repeat(END-FLAT,6)]
    b=BSpline(k,np.eye(len(k)-6),5)
    S=[]
    for j in range(3):
        z=b(np.clip(s,EDGE,END-FLAT),nu=j)[:,3:-3]
        z[(s<=EDGE)|(s>=END-FLAT)]=0.;S.append(z)
    P=[]
    for j in range(3):
        v=[np.ones(len(p)) if j==0 else np.zeros(len(p))]
        for k in range(1,FREQ+1):
            v.extend([k**j*np.cos(k*p+j*np.pi/2),k**j*np.sin(k*p+j*np.pi/2)])
        P.append(np.array(v).T)
    return np.stack([np.einsum('si,pj->spij',S[i],P[j]).reshape(len(s),len(p),SCALARS)
                           for i,j in SIX],axis=2)
class Grid(original.Grid):
    def __init__(self,nr,na,parent):
        super().__init__(nr,na)
        self.parent_q=np.asarray(parent,dtype='<f8').copy()
        self.retain=super().jets(self.parent_q).copy();self.B=scalar(self.s,self.phi)
    def jets(self,q):return self._added(np.ascontiguousarray(q,dtype='<f8').tobytes())
    @lru_cache(maxsize=2)
    def _added(self,key):
        q=np.frombuffer(key,dtype='<f8').reshape(-1,3)
        return self.retain+self.B@q

def dot(x,y):return np.einsum('...i,...i->...',x,y)
def norm(x):return np.linalg.norm(x,axis=-1)
class Builder:
    def __init__(self):self.blocks=[];self.values=[];self.classes={}
    def add(self,kind,J,val,w):
        val=np.atleast_1d(val);a=np.asarray(J,float).reshape(len(val),N)
        w=np.broadcast_to(np.asarray(w,float),val.shape)
        if not(np.isfinite(a).all() and np.isfinite(val).all() and np.isfinite(w).all()):
            raise ArithmeticError('nonfinite derivative of '+kind)
        self.blocks.append(csr_matrix(a*w[:,None]));self.values.append(val*w)
        self.classes[kind]=self.classes.get(kind,0)+len(val)
    def solve(self,reg,trust):
        A=vstack(self.blocks,format='csr');b=-np.concatenate(self.values)
        nrm=np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2)
        safe=np.maximum(nrm,.15);M=A.multiply(1/safe[None,:]).tocsr()
        eq=vstack((M,eye(N,format='csr').multiply(reg/safe)),format='csr')
        res=lsmr(eq,np.r_[b,np.zeros(N)],atol=2e-7,btol=2e-7,maxiter=300)
        z=res[0]/safe;mx=np.max(abs(z));z*=min(1.,trust/max(1e-14,mx))
        return z,dict(rows=A.shape[0],columns=N,nonzero=A.nnz,iterations=int(res[2]),
                  stop=int(res[1]),actual_peak_coefficient=float(np.max(abs(z))),
                  linear_residual=float(np.linalg.norm(A@z-b)),classes=self.classes)

def stack_terms(b,idx,terms):
    z=np.zeros((len(idx),SCALARS,3))
    for d,v in terms.items():
        z+=b[idx,d,:,None]*v[:,None,:]
    return z

class Observed:
    def __init__(self,g,q,row):
        self.g=g;self.r=row;self.b=g.B.reshape(-1,6,SCALARS)
        self.Y=g.jets(q).reshape(-1,6,3);p,t,v,*_=np.moveaxis(self.Y,1,0)
        self.cross=np.cross(t,v);self.n=self.cross/norm(self.cross)[:,None]
        e=dot(t,t);f=dot(t,v);gg=dot(v,v);det=norm(self.cross)**2
        self.dualT=(gg[:,None]*t-f[:,None]*v)/det[:,None]
        self.dualV=(e[:,None]*v-f[:,None]*t)/det[:,None]
        self.states=[g.state(q,beta) for beta in PHASES]
        self.D=row['diameter'];i,j=row['diameter_pair']
        v0=self.states[0][0][i]-self.states[0][0][j];v0=v0/self.D
        self.jd=self.pair(0,i,j,v0)
    def point(self,phase,i,v,n=None):
        g=self.g
        if i<g.active_start or i>=g.active_stop:return np.zeros((SCALARS,3))
        a,p=divmod(int(i-g.active_start),g.na);beta=PHASES[phase]
        p=(p-round(beta*g.na/(2*np.pi)))%g.na;index=a*g.na+p
        base=g.B[a,p];z=base[0,:,None]*rotate(np.asarray(v,float),-beta)
        if n is not None:
            u=rotate(np.asarray(n,float),-beta)
            z-=((u@self.dualT[index])*base[1]+(u@self.dualV[index])*base[2])[:,None]*self.n[index]
        return z
    def pair(self,ph,i,j,v):
        return self.point(ph,i,v)-self.point(ph,j,v)
    def continuum_rows(self,buf,wacc,reg):
        # Exact differentials of the actual two-jet representation at these entire angular meshes.
        y=self.Y;b=self.b
        p,t,v,aa,ab,vv=np.moveaxis(y,1,0)
        raw_s=np.repeat(self.g.s,self.g.na);d,u,_=material(raw_s);e=dot(t,t);f=dot(t,v);gg=dot(v,v)
        active=np.flatnonzero((raw_s>EDGE)&(raw_s<END-FLAT))
        for chunk in np.array_split(active,max(1,(len(active)+95)//96)):
            idx=chunk;T=t[idx];V=v[idx];A=aa[idx];M=ab[idx];C=vv[idx]
            D=d[idx,None];U=u[idx]
            def add(kind,val,term,w):
                buf.add(kind,stack_terms(b,idx,term),val,w)
            W=1./np.sqrt(len(active))
            add('radial Gram',e[idx]-1,{1:2*T},W)
            add('mixed Gram',f[idx]/D[:,0],{1:V/D,2:T/D},1.4*W)
            add('angular Gram',gg[idx]/D[:,0]**2-1,{2:2*V/D**2},1.15*W)
            add('geodesic radial tangency',dot(T,A),{1:A,3:T},W*wacc)
            add('geodesic angular tangency',dot(V,A)/D[:,0],{2:A/D,3:V/D},W*wacc)
            add('mixed radial drift',(dot(A,V)+dot(T,M))/D[:,0],
                {1:M/D,2:A/D,3:V/D,4:T/D},W*wacc*.65)
            add('angular radial drift',dot(V,M)/D[:,0]-U,{2:M/D,4:V/D},W*wacc*.65)
            # Current principal directions, normalized in the true first form, for both curvature signs.
            G=np.stack((e[idx],f[idx],f[idx],gg[idx]),axis=1).reshape(-1,2,2)
            n=self.n[idx];L=dot(n,A);m=dot(n,M);h=dot(n,C)
            II=np.stack((L,m,m,h),axis=1).reshape(-1,2,2)
            chol=np.linalg.cholesky(G);inv=np.linalg.inv(chol)
            eig,dirs=np.linalg.eigh(inv@II@np.swapaxes(inv,-1,-2))
            dirs=np.swapaxes(inv,-1,-2)@dirs
            for j in (0,1):
                k=eig[:,j];ds=dirs[:,0,j];dp=dirs[:,1,j]
                c=ds[:,None]**2*A+2*(ds*dp)[:,None]*M+dp[:,None]**2*C
                vec=ds[:,None]*T+dp[:,None]*V
                vt=-dot(c,self.dualT[idx])[:,None]*n-2*(k*ds)[:,None]*vec
                vp=-dot(c,self.dualV[idx])[:,None]*n-2*(k*dp)[:,None]*vec
                J=stack_terms(b,idx,{1:vt,2:vp,3:ds[:,None]**2*n,4:2*(ds*dp)[:,None]*n,5:dp[:,None]**2*n})
                worst=np.abs(.1*self.D*k)
                scale=np.sign(k)*.1*self.D/np.maximum(worst,1e-12)
                jd=J*scale[:,None,None]+(.1*np.abs(k)/np.maximum(worst,1e-12))[:,None,None]*self.jd
                keep=worst>.92
                if np.any(keep):buf.add('both signed principal curvatures',jd[keep],np.log(worst[keep]),2.3*W)
            # Encourage a well-conditioned meridional and angular differential independently of max stretch.
            Ga=G.copy();Ga[:,0,1]/=D[:,0];Ga[:,1,0]/=D[:,0];Ga[:,1,1]/=D[:,0]**2
            eig,tan=np.linalg.eigh(Ga);small=eig[:,0]<.65
            if np.any(small):
                a=tan[:,0,0];p0=tan[:,1,0]/D[:,0];vec=a[:,None]*T+p0[:,None]*V
                jj=stack_terms(b,idx,{1:2*a[:,None]*vec,2:2*p0[:,None]*vec})
                buf.add('lower metric eigenvalue',jj[small],eig[small,0]-.65,2.6*W)
            # Physical thin-plate regularizer on the change, with zero right-hand side.
            if reg:
                for a0,wt in ((3,1.),(4,.6),(5,.35)):
                    for axis in np.eye(3):
                        add('spatial second-jet regularization',np.zeros(len(idx)),{a0:np.broadcast_to(axis,T.shape)},reg*wt*W)
    def pair_rows(self,buf):
        D=self.D;t=.1*D;jd=self.jd
        for j,(P,n,_,_) in enumerate(self.states):
            for _,a,b,sg in self.r['contacts'][j]:
                d=P[b]-P[a];rr=d@d;R=2*t*sg*(n[a]@d)/rr
                if R<=.98:continue
                dv=(2*t*sg*n[a]-2*R*d)/rr;dn=2*t*sg*d/rr
                J=self.point(j,b,dv)+self.point(j,a,-dv,dn)+R/D*jd
                buf.add('ordered source ball',J/R,np.log(R),.4)
            for _,a,b,sg in self.r['complementary_contacts'][j]:
                d=P[b]-P[a];rr=d@d;ns=n[a]+n[b];dn=n[b]-n[a]
                R=(t*t*(dn@dn)+2*t*sg*(d@ns))/rr
                if R<=.98:continue
                v=(2*t*sg*ns-2*R*d)/rr
                ca=(2*t*sg*d-2*t*t*dn)/rr;cb=(2*t*sg*d+2*t*t*dn)/rr
                J=self.point(j,b,v,cb)+self.point(j,a,-v,ca)+(.2*t*(dn@dn)+.2*sg*(d@ns))/rr*jd
                buf.add('complementary centers',J/R,np.log(R),.52)
        P,n,_,_=self.states[0]
        for row in self.r['support']['all']+self.r['support']['hard']+[self.r['support']['upward_hard']]:
            v,a,b,z=row;z=np.asarray(z)
            if v<=0.:continue
            J=self.point(0,a,z,-t*z)-self.point(0,b,z)+.1*(1-z@n[a])*jd
            buf.add('interior support on a whole hull face',J/D-v/D**2*jd,v/D,1.6)
        for kind,two in (('ball_ball',True),('ball_vertex',False)):
            val,a,b=self.r['phase_zero_interior'][kind]
            if val<=.998:continue
            d=P[a]-t*n[a]-P[b]+(t*n[b] if two else 0.)
            v=d/max(norm(d),1e-18)
            J=self.point(0,a,v,-t*v)-self.point(0,b,v,-t*v if two else None)
            coeff=-v@n[a]+(v@n[b] if two else 0.)+(2 if two else 1)
            buf.add('interior diameter',J/D+(.1*coeff-val)*jd/D,val-1,2.)
        ow=self.r['joint_macro'];j=ow['source_phase'];k=ow['target_phase'];a=ow['source']
        W=self.states[j][0][a];Q,N=self.states[k][:2]
        if ow['outside_upper']>=ow['inside_upper']:
            b=ow['inward'];d=W-Q[b]+t*N[b];v=d/max(norm(d),1e-18)
            J=self.point(j,a,v)-self.point(k,b,v,-t*v)+.1*(v@N[b])*jd
            if ow['outside_upper']<.31:
                buf.add('witness to actual inward target ball',J/D-(norm(d)/D**2)*jd,
                     ow['outside_upper']-.30,3.5)
        else:
            b=ow['far'];d=W-Q[b];v=d/max(norm(d),1e-18)
            b0,b1=ow['target_phase_diameter_pair']
            size=ow['target_phase_diameter'];direction=(Q[b0]-Q[b1])/size
            limit=(size-norm(d))/D
            if limit<=ow['inside_upper']+1.e-12:
                raw=self.pair(k,b0,b1,direction)-self.point(j,a,v)+self.point(k,b,v)
                JJ=(raw-limit*jd)/D
            else:
                b=ow['outward'];d=W-Q[b]-t*N[b];v=d/max(norm(d),1e-18)
                raw=self.point(j,a,v)-self.point(k,b,v,t*v)-.1*(v@N[b])*jd
                JJ=raw/D-(norm(d)/D**2)*jd
            if ow['inside_upper']<.31:
                buf.add('inside branch target diameter and actual exterior ball',JJ,ow['inside_upper']-.3,3.5)
        # Every source label is kept with its independently attained full opposing triangle.
        f=ow['target_triangle']
        ids=self.g.tri[f];V=Q[ids];p0,p1,p2=V;ab=p1-p0;ac=p2-p0
        z=np.linalg.lstsq(np.array([ab,ac]).T,W-p0,rcond=None)[0]
        weights=np.r_[1-z.sum(),z];feet=[]
        if min(weights)>=0:feet.append(weights)
        for i,b in ((0,1),(1,2),(2,0)):
            dv=V[b]-V[i];r0=float(np.clip((W-V[i])@dv/max(dv@dv,1e-30),0,1))
            t0=np.zeros(3);t0[i]=1-r0;t0[b]=r0;feet.append(t0)
        weights=min(feet,key=lambda z:norm(W-z@V));d=W-weights@V;dist=norm(d)
        if dist>1e-12 and dist/D<.31:
            v=d/dist;J=self.point(j,a,v)-sum(z*self.point(k,int(b),v) for b,z in zip(ids,weights))
            buf.add('true witness and complete nearest triangle',J/D-(dist/D**2)*jd,dist/D-.30,5.)

    def moment_rows(self,buf):
        # Dual support of six signed end moments on each physical normal trace.
        # Trapezoids here give a sampled finite model. No quadrature error bound is assumed.
        ys=self.Y.reshape(len(self.g.s),self.g.na,6,3)
        pieces=((EDGE,original.MID),(original.MID,END-FLAT),(EDGE,END-FLAT))
        worst=[]
        for left,right in pieces:
            ids=np.flatnonzero((self.g.s>=left)&(self.g.s<=right))
            ss=self.g.s[ids];length=right-left
            dm=np.diff(ss)/length;weights=np.r_[dm[0],dm[:-1]+dm[1:],dm[-1]]/2
            lam=(right-ss)/length
            if ss[0]!=left or ss[-1]!=right:raise ValueError('missing original end moment trace')
            for angle in range(self.g.na):
                idx=ids*self.g.na+angle;nn=self.n[idx];lo=idx[0];hi=idx[-1]
                p=ys[ids,angle,0];T=ys[ids,angle,1]
                target=np.r_[T[-1]-T[0],(p[-1]-p[0])/length-T[0]]
                B=np.column_stack((nn,lam[:,None]*nn))
                eye_m=np.eye(len(ids))
                cone=np.vstack((np.column_stack((B,-eye_m)),np.column_stack((-B,-eye_m))))
                t=.1*self.D/length
                res=linprog(np.r_[-t*target,weights],A_ub=cone,b_ub=np.zeros(2*len(ids)),
                     bounds=[(-1.,1.)]*6+[(0.,None)]*len(ids),method='highs')
                if not res.success:raise ArithmeticError(res.message)
                a=res.x[:3];b=res.x[3:6];direction=a+lam[:,None]*b
                proj=dot(nn,direction);datum=float(target@res.x[:6]);gap=t*datum-weights@abs(proj)
                worst.append((float(gap),float(left),float(right),angle,res.x[:6].tolist()))
                if gap<=1e-9:continue
                jac=t*(self.b[hi,1,:,None]*a-self.b[lo,1,:,None]*(a+b)+
                       (self.b[hi,0]-self.b[lo,0])[:,None]*b/length)+(.1*datum/length)*self.jd
                # Differences of the upper and lower inequality multipliers select a valid
                # subgradient of the LP support objective, including nonsmooth zero atoms.
                m=len(ids);dual=res.ineqlin.marginals[:m]-res.ineqlin.marginals[m:]
                for ix,v,weight in zip(idx,direction,dual,strict=True):
                    jac-=weight*((v@self.dualT[ix])*self.b[ix,1]+
                                 (v@self.dualV[ix])*self.b[ix,2])[:,None]*self.n[ix]
                buf.add('signed six end moments on the actual normal trace',jac,gap,.9/np.sqrt(self.g.na))
        return sorted(worst,reverse=True)[:8]
