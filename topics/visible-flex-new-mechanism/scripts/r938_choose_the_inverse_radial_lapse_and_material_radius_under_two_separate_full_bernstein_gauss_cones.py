"""Alternate the inverse radial lapse and the material radius under complete Bernstein curvature bounds."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import linprog
from flint import arb
import r938_fit_a_curvature_certified_rotational_metric_with_two_exact_donor_jets_to_one_complete_returned_wide_world as old

def ar(x):return old.ar(x if isinstance(x,Q) else Q(float(x)))

def casteljau(c,x):
    c=list(c)
    for i in range(len(c)-1):c=[a*(1-x)+b*x for a,b in zip(c[:-1],c[1:])]
    return c[0]

def left_part(c,x):
    q=list(c);r=[q[0]]
    while len(q)>1:
        q=[a*(1-x)+b*x for a,b in zip(q[:-1],q[1:])];r.append(q[0])
    return r

class Edges:
    def __init__(self,state,receipt,L,S,cut):
        self.L=L;self.S=S;self.cut=cut;self.oldL=Q(state['length'])
        left,right=[[old.core.interval_from_pair(v) for v in row] for row in receipt['exact_donor_jets']]
        A,G=old.terminal_base(left,right,ar(self.oldL),state['degree']);inc=list(map(Q,state['coefficient_increments']));m=state['degree']-5
        for j in range(m):
            A[3+j]+=ar(inc[j]);G[3+j]+=ar(inc[j+m])
        self.raw=(A,G);self.polys=[BPoly(old.mid(c)[:,None],[0,1]) for c in self.raw]
    def jets(self,t,side):
        L,S,cut=map(ar,(self.L,self.S,self.cut));t=ar(t)
        if side:
            th=cut+(1-t)*L/S;p=S*th.sin()
            return [1/L**2,arb(0),arb(0)],[p,-L*th.cos(),-p*(L/S)**2]
        x=t*L/ar(self.oldL);values=[]
        for raw in self.raw:
            c=list(raw);j=[]
            for k in range(3):
                j.append(casteljau(c,x)*(L/ar(self.oldL))**k);c=[(len(c)-1)*(v-u) for u,v in zip(c[:-1],c[1:])]
            values.append(j)
        (A,at,att),(g,gp,gpp)=values;al=1/(L*L*A);p=g.sqrt()
        return [al,-al*at/A,al*(2*(at/A)**2-att/A)],[p,gp/(2*p),gpp/(2*p)-gp**2/(4*p**3)]
    def read(self,t,side):
        if side:return np.full_like(t,1/self.L**2),self.S*np.sin(self.cut+(1-t)*self.L/self.S)
        x=t*self.L/float(self.oldL)
        return 1/(self.L**2*self.polys[0](x)),np.sqrt(self.polys[1](x))
    def outside(self,left,right,kmax):
        x=ar(left)*ar(self.L)/ar(self.oldL);coef=[left_part(c,x) for c in self.raw]
        top=ar(self.cut)+(1-ar(right))*ar(self.L)/ar(self.S)
        positive=ar(self.cut)>0 and top<arb.pi() and top>=ar(self.cut)
        return old.core.gauss(*coef,ar(left)*ar(self.L),Q(float(kmax)),4),bool(positive and 1/ar(self.S)**2 < ar(kmax))

def form(field):
    F=field
    return np.stack((np.einsum('tuj,tuj->tu',F[1],F[1]),np.einsum('tuj,tuj->tu',F[1],F[2]),np.einsum('tuj,tuj->tu',F[2],F[2])))

def five(a,b,h):
    f,d,g=a;t,w,z=b
    return [f,f+h*d/5,f+2*h*d/5+h*h*g/20,t-2*h*w/5+h*h*z/20,t-h*w/5,t]

def multiply(a,b):
    n,m=len(a)-1,len(b)-1
    return [sum(comb(n,j)*comb(m,k-j)*a[j]*b[k-j] for j in range(max(0,k-m),min(n,k)+1))/comb(n+m,k)
            for k in range(n+m+1)]

def elevated(c,n):
    return multiply(c,[1]*(n+1-len(c)+1))

def curvature(a,p,h):
    ap=[5*(b-c)/h for c,b in zip(a[:-1],a[1:])]
    pp=[5*(b-c)/h for c,b in zip(p[:-1],p[1:])];ppp=[4*(b-c)/h for c,b in zip(pp[:-1],pp[1:])]
    return [v+w/2 for v,w in zip(multiply(a,ppp),multiply(ap,pp))]

class Profiles:
    def __init__(self,edges,knots,kmax):
        self.e=edges;self.x=np.asarray(knots);self.kmax=kmax;self.working_k=kmax-.015;self.n=len(knots);self.size=3*self.n
        self.bounds=[edges.jets(self.x[0],0),edges.jets(self.x[-1],1)]
        self.terminal=np.array([[float(v.mid()) for v in self.bounds[j][k]] for k in range(2) for j in range(2)]).reshape(2,2,3)
        I=np.eye(self.size).reshape(self.n,3,self.size)
        self.B=[np.array(five(I[i],I[i+1],h)) for i,h in enumerate(np.diff(self.x))]
        self.eye=I
    def basis(self,t):
        t=np.clip(t,self.x[0],self.x[-1]);i=np.clip(np.searchsorted(self.x,t,side='right')-1,0,self.n-2)
        c=(t-self.x[i])/(self.x[i+1]-self.x[i]);m=np.column_stack([comb(5,j)*c**j*(1-c)**(5-j) for j in range(6)])
        return np.einsum('ti,tij->tj',m,np.array(self.B)[i])
    def read(self,t,v):
        t=np.asarray(t);M=self.basis(t);a,p=M@v[0],M@v[1]
        for side,mask in enumerate((t<self.x[0],t>self.x[-1])):
            if mask.any():a[mask],p[mask]=self.e.read(t[mask],side)
        return a,p
    def initial(self):
        vals=[]
        for j in range(2):
            ends=self.terminal[j];poly=BPoly.from_derivatives(self.x[[0,-1]],ends)
            vals.append(np.column_stack([poly(self.x,nu=k) for k in range(3)]).ravel())
        return np.array(vals)
    def polytope(self,k,v):
        M=[];rhs=[];lo=.12 if k==0 else .25;hi=1.85 if k==0 else 1.65
        for i,b in enumerate(self.B):
            h=self.x[i+1]-self.x[i]
            if k==0:
                p=b@v[1];cur=np.array(curvature(list(b),list(p),h));ref=np.array(elevated(list(p),8))*self.working_k
                M.extend((cur,-cur));rhs.extend((ref,ref))
            else:
                a=b@v[0];cur=np.array(curvature(list(a),list(b),h));ref=np.array(elevated(list(b),8))*self.working_k
                M.extend((cur-ref,-cur-ref));rhs.extend((np.zeros(9),np.zeros(9)))
            M.extend((b,-b));rhs.extend((np.full(6,hi),np.full(6,-lo)))
        Aeq=np.concatenate([self.eye[0],self.eye[-1]]);beq=self.terminal[k].ravel()
        return np.vstack(M),np.concatenate(rhs),Aeq,beq
    def starting_field(self,t,I):
        v=self.initial();inside=(t>=self.x[0])&(t<=self.x[-1]);M=self.basis(t[inside])
        data=[]
        for j in range(2):
            w=I[0 if j==0 else 2,inside];m=(w.max(axis=1)+w.min(axis=1))/2
            data.append(1/m if j==0 else np.sqrt(m))
        self.initial_lp=[]
        for k in (0,1,0):
            A,b,eq,beq=self.polytope(k,v);n=self.size;nsite=len(M);z=np.zeros((len(A),nsite))
            sc=np.tile([.0003,.00015,.00002],self.n);add=np.diag(sc)
            T=np.block([[A,z,np.zeros((len(A),n))],
                        [M,-np.eye(nsite),np.zeros((nsite,n))],[-M,-np.eye(nsite),np.zeros((nsite,n))],
                        [add,np.zeros((n,nsite)),-np.eye(n)],[-add,np.zeros((n,nsite)),-np.eye(n)]])
            rhs=np.r_[b,data[k],-data[k],sc*v[k],-sc*v[k]]
            lp=linprog(np.r_[np.zeros(n),np.ones(nsite),np.ones(n)],A_ub=T,b_ub=rhs,A_eq=np.pad(eq,((0,0),(0,nsite+n))),b_eq=beq,
                       bounds=[(None,None)]*n+[(0,None)]*(nsite+n),method='highs')
            self.initial_lp.append(dict(coefficient=k,status=int(lp.status)))
            if lp.success:v[k]=lp.x[:n];v[k,:3],v[k,-3:]=self.terminal[k]
        return v
    def update(self,k,v,t,I,steps):
        inside=(t>=self.x[0])&(t<=self.x[-1]);x=t[inside];M=self.basis(x);E,F,G=I[:,inside]
        alpha,p=self.read(x,v);A0,b0,eq,eqb=self.polytope(k,v);A=np.vstack((A0,M,-M))
        # Directed verification is separate. These LPs select the movable interior coefficients.
        def box(eps):
            bot,top=1-eps,1+eps
            if k==1:
                left=E-bot/alpha[:,None];right=top/alpha[:,None]-E
                if min(left.min(),right.min())<=0:return None
                low=np.max((G+F**2/right)/top,axis=1);high=np.min((G-F**2/left)/bot,axis=1)
                if min(high)<=0 or max(low-high)>0:return None
                return np.sqrt(low),np.sqrt(high)
            left=G-bot*p[:,None]**2;right=top*p[:,None]**2-G
            if min(left.min(),right.min())<=0:return None
            low=np.max((E+F**2/right)/top,axis=1);high=np.min((E-F**2/left)/bot,axis=1)
            if min(high)<=0 or min(low)<=0 or max(low-high)>0:return None
            return 1/high,1/low
        lp_calls=0
        def solve(eps):
            nonlocal lp_calls
            bd=box(eps)
            if bd is None:return None
            # Penalize actual change of all three nodal data and thereby choose a definite feasible point.
            low,high=bd;n=self.size;sc=np.tile([1.,.11,.008],self.n)
            R=np.block([[A,np.zeros((len(A),n))],[np.diag(sc),-np.eye(n)],[-np.diag(sc),-np.eye(n)]])
            b=np.r_[b0,high,-low,sc*v[k],-sc*v[k]]
            lp_calls+=1
            lp=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=R,b_ub=b,A_eq=np.pad(eq,((0,0),(0,n))),b_eq=eqb,
                       bounds=[(None,None)]*n+[(0,None)]*n,method='highs')
            return lp.x[:n] if lp.success else None
        a,b=0.,.985;win=solve(b);calls=1
        if win is None:return v,dict(fitted=False,feasibility_calls=calls,linear_programs=lp_calls)
        for _ in range(steps):
            mid=(a+b)/2;z=solve(mid);calls+=1
            if z is None:a=mid
            else:b=mid;win=z
        new=v.copy();new[k]=win;new[k,:3],new[k,-3:]=self.terminal[k]
        return new,dict(fitted=True,epsilon_work=float(b),feasibility_calls=calls,linear_programs=lp_calls)
    def certify(self,v):
        proof=[];minimumP=1e6;minimumA=1e6;small=1e8;cert=True
        for i in range(self.n-1):
            h=ar(self.x[i+1])-ar(self.x[i]);g=[]
            for k in range(2):
                nodes=v[k].reshape(self.n,3);a=self.bounds[0][k] if i==0 else list(map(ar,nodes[i]))
                b=self.bounds[1][k] if i==self.n-2 else list(map(ar,nodes[i+1]))
                g.append(five(a,b,h))
            alpha,p=g;K=curvature(alpha,p,h);P=elevated(p,8)
            pos=min(float(x.lower()) for x in p);ap=min(float(x.lower()) for x in alpha)
            margin=min(float((ar(self.kmax)*y-abs(x)).lower()) for x,y in zip(K,P))
            ok=all(x>0 for x in p+alpha) and all(ar(self.kmax)*y>=abs(x) for x,y in zip(K,P))
            cert=cert and ok;minimumP=min(minimumP,pos);minimumA=min(minimumA,ap);small=min(small,margin)
            proof.append(dict(span=i,positive=bool(ok),margin=margin))
        other,cap=self.e.outside(self.x[0],self.x[-1],self.kmax)
        return dict(passed=bool(cert and other[-1] and cap),open_left_gauss=other,open_right_gauss=cap,
                    minimum_center_radius=minimumP,minimum_inverse_lapse=minimumA,minimum_bernstein_gauss_margin=small,spans=proof)
