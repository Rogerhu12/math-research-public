"""Positive-weight tensor-product Bernstein controls on the helical sphere, with one common double pole."""
from fractions import Fraction as Q
from math import comb
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack
import numpy as np
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import half,world,lookup
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket,physical_time_for
from r938_complete_endpoint_matrix_differentials_for_the_cubic_helical_coordinate_fields import AffineControls
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import TerminalArc

D=7
def weight(i,n):
    return 1+2*Q(comb(i,2),comb(n,2))+Q(comb(i,4),comb(n,4))

W=np.asarray([weight(i,7) for i in range(8)],dtype=object)
W4=[weight(i,4) for i in range(5)]
LIFT=np.asarray([[Q(comb(3,j)*comb(4,i-j),comb(7,i))*W4[i-j]/W[i] if 0<=i-j<=4 else Q(0)
                  for j in range(4)] for i in range(8)],dtype=object)
if any(sum(row)!=1 for row in LIFT) or min(W)<=0:raise ArithmeticError('invalid exact rational lifting')

def weights(s):
    b=np.array([comb(7,i)*float(W[i])*s**i*(1-s)**(7-i) for i in range(8)])
    return b/((1+s*s)**2)

def rational_lookup(nodes,q,t):
    if t==nodes[0]:return q[0]
    if t==nodes[-1]:return q[-1]
    e,h=bracket(nodes,t)
    return np.tensordot(weights(h),q[7*e:7*e+8],axes=(0,0))

def lifts(cubic):
    return np.tensordot(LIFT.astype(float),cubic,axes=(1,0))

def subdivisions(depth):
    out=[np.eye(8)]
    for _ in range(depth):out=[x for m in out for x in half(m)]
    rows=[]
    for p in out:
        mass=p@W.astype(float)
        C=p*W.astype(float)[None,:]/mass[:,None]
        pairs=[]
        for k in range(15):
            a=[(i,k-i,comb(7,i)*comb(7,k-i)*mass[i]*mass[k-i]) for i in range(8) if 0<=k-i<8]
            den=sum(r[2] for r in a);pairs.append([(i,j,w/den) for i,j,w in a])
        rows.append((C,pairs))
    return rows

class RationalShell(AffineControls):
    def observe(self,t,table,diff=False):
        m=self.mesh;t=float(t);m.select(t)
        old=lookup(self.nodes,self.old,t);new=rational_lookup(self.nodes,table,t)
        a=np.vstack((old[:-6],new,old[-6:]))
        row,packet=m.sample(np.stack((a,np.zeros_like(a))),1.,self.tau)
        e,h=bracket(self.nodes,t)
        row=dict(row,geometric_time=t,physical_time=physical_time_for(self.nodes,t),edge=e,fraction=h)
        if t==1.:row['both_parities']=m.parity(packet)
        cuts=[]
        if diff:
            moments=[np.stack(tab.moments(t,m.seed,a[-6:].ravel(),a[:-6]),axis=1) for tab in m.short.tables]
            cuts=[(k,float(v),e,h,J) for k,v,J in TerminalArc.cuts(self.adapter,packet,row,moments,1.) if k in (1,2)]
        return row,cuts

def spectra(m):
    a,b,c=m[...,0,0],(m[...,0,1]+m[...,1,0])/2,m[...,1,1]
    d=np.hypot((a-c)/2,b)
    return (a+c)/2-d,(a+c)/2+d

def product(x,y):return x@y.swapaxes(-1,-2)

class RationalGram:
    def __init__(self,mesh,nodes,table,extra,depth):
        self.mesh=mesh;self.cells=subdivisions(depth)
        self.t0=[lifts(mesh.W@world(mesh,nodes,table,e)[:,:,1:3]) for e in range(len(nodes)-1)]
        self.b=mesh.W@extra[:,1:3]
    def read(self,q,d,need_rows):
        high=-np.inf;low=np.inf;actual_high=-np.inf;actual_low=np.inf
        rows=[];worst=[None,None]
        for e,t0 in enumerate(self.t0):
            ii=slice(7*e,7*e+8)
            t=t0+self.b@q[ii,None];step=self.b@d[ii,None]
            for cell,(C,all_pairs) in enumerate(self.cells):
                A=np.einsum('ij,jnab->inab',C,t,optimize=True)
                change=np.einsum('ij,jnab->inab',C,step,optimize=True)
                now=A+change
                # Symmetric products allow the two ordered cross terms to share work.
                for k,pairs in enumerate(all_pairs):
                    g=np.zeros((len(self.b),2,2));dl=np.zeros_like(g);dh=np.zeros_like(g)
                    for i,j,w in pairs:
                        if j<i:continue
                        m=product(now[i],now[j])
                        g+=w*(m if i==j else m+m.swapaxes(1,2))
                        s=(change[i]+change[j])/2;v=(change[i]-change[j])/2
                        mult=w if i==j else 2*w
                        dl+=mult*product(s,s);dh+=mult*product(v,v)
                    lower,upper=g-dl,g+dh
                    l,_=spectra(lower);_,u=spectra(upper)
                    la,ua=spectra(g);actual_high=max(actual_high,float(np.max(ua)));actual_low=min(actual_low,float(np.min(la)))
                    for sign,field,M in ((1,u-1.,upper),(-1,1.-l,lower)):
                        site=int(np.argmax(field));score=float(field[site])
                        if sign==1 and score>high:high=score;worst[0]=(e,cell,k,self.mesh.label(site))
                        if sign==-1 and 1.-score<low:low=1.-score;worst[1]=(e,cell,k,self.mesh.label(site))
                        if not need_rows:continue
                        _,V=np.linalg.eigh(M[site]);v=V[:,1 if sign==1 else 0]
                        B=v@self.b[site];J=np.zeros((8,len(B),3))
                        a=A[:,site];current=now[:,site]
                        for i,j,w in pairs:
                            if j<i:continue
                            w=w if i==j else 2*w
                            cs=(C[i]+C[j])/2;cd=(C[i]-C[j])/2
                            if sign==1:
                                z=v@((current[i]+current[j])/2);b=v@((a[i]-a[j])/2)
                                plus,minus=cs[:,None]*z,cd[:,None]*b
                            else:
                                z=v@((current[i]-current[j])/2);b=v@((a[i]+a[j])/2)
                                plus,minus=cd[:,None]*z,cs[:,None]*b
                            J+=2*w*(plus-minus)[:,None,:]*B[None,:,None]
                        rows.append((score,e,sign,J))
        rows.sort(key=lambda x:x[0],reverse=True)
        return dict(upper=high+1.,lower=low,actual_upper=actual_high,actual_lower=actual_low,
                    error=max(high,1.-low),witness=worst,degree=14,denominator='(1+s*s)^4'),rows

def gradient_step(table,gram,physical,peaks,trial,trust,envelope):
    nr,nc,_=table.shape;size=nr*nc*3
    row_ids=[];cols=[];data=[];rhs=[]
    def append(k,y,e,J):
        r=len(rhs)
        j=np.arange(7*e*nc*3,(7*e+8)*nc*3)
        g=J.reshape(-1)
        # Linearize at the actual trial, keeping the affine offset.
        rhs.append(float((-y+g@trial.ravel()[j])/peaks[k]))
        f=np.flatnonzero(g)
        row_ids.extend([r]*(len(f)+1));cols.extend(j[f].tolist()+[size+k])
        data.extend((g[f]/peaks[k]).tolist()+[-1.])
    for score,e,sign,J,at in gram:
        # Rows from previous separation points have a stored origin intercept.
        append(0 if sign==1 else 3,score+float(np.sum(J*(trial[7*e:7*e+8]-at))),e,J)
    for k,y,e,h,J in physical:
        if k not in (1,2):continue
        temporal=weights(h)
        g=temporal[:,None,None]*J[None]
        # Physical rows remain first derivatives at the received current table.
        append(k,y+float(np.sum(g*trial[7*e:7*e+8])),e,g)
    G=coo_matrix((data,(row_ids,cols)),shape=(len(rhs),size+4)).tocsr()
    # Normalize by actual column derivatives so simultaneous first and second jets
    # get physical step sizes. First frame is the frozen source of the target.
    scale=np.maximum(1.,np.asarray(abs(G[:,:size]).max(axis=0).toarray()).ravel())
    from scipy.sparse import diags
    G=G@diags(np.r_[1/scale,np.ones(4)])
    # Split the signed variables to penalize actual scaled movement. Variables
    # absent from the active cuts then stay at zero instead of a box endpoint.
    G=hstack((G[:,:size],-G[:,:size],G[:,size:]),format='csr')
    limits=[(0.,0.)]*(3*nc)+[(0.,trust)]*(size-3*nc)
    bounds=limits+limits+[(0.,envelope)]*4
    sol=linprog(np.r_[np.full(2*size,0.00025),[1.,.42,.52,.38]],A_ub=G,b_ub=np.asarray(rhs),bounds=bounds,method='highs')
    meta=dict(status=int(sol.status),message=sol.message,rows=len(rhs))
    if not sol.success:return None,meta
    return ((sol.x[:size]-sol.x[size:2*size])/scale).reshape(table.shape),dict(meta,predicted=(sol.x[2*size:]*peaks).tolist())
