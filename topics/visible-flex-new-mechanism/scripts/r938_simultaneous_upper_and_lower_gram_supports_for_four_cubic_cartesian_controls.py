"""Joint finite Cartesian supports for all six-degree Gram coefficients on a cubic time interval."""
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import half,world,weights

PAIRS=[[(i,k-i,comb(3,i)*comb(3,k-i)/comb(6,k))
        for i in range(4) if 0<=k-i<4] for k in range(7)]

def subdivision(depth):
    cells=[np.eye(4)]
    for _ in range(depth):
        cells=[v for c in cells for v in half(c)]
    return cells

def product(x,y):
    return x@y.swapaxes(-1,-2)

def spectra(m):
    a,b,c=m[...,0,0],(m[...,0,1]+m[...,1,0])/2,m[...,1,1]
    d=np.hypot((a-c)/2,b)
    return (a+c)/2-d,(a+c)/2+d

class ArcGram:
    def __init__(self,mesh,nodes,table,extra,depth):
        self.mesh=mesh
        self.t0=[mesh.W@world(mesh,nodes,table,e)[:,:,1:3] for e in range(len(nodes)-1)]
        self.b=mesh.W@extra[:,1:3]
        self.cells=subdivision(depth)

    def read(self,q,d,need_rows):
        """q and d are new spatial controls; only d enters the two finite-step quadratic losses."""
        high=-np.inf;low=np.inf;actual_high=-np.inf;actual_low=np.inf
        rows=[];worst=[None,None]
        for e,t in enumerate(self.t0):
            ii=slice(3*e,3*e+4)
            t=t+self.b@q[ii,None]
            delta=self.b@d[ii,None]
            for cell,C in enumerate(self.cells):
                A=np.einsum('ij,jnab->inab',C,t,optimize=True)
                change=np.einsum('ij,jnab->inab',C,delta,optimize=True)
                now=A+change
                for k,pairs in enumerate(PAIRS):
                    g=np.zeros((len(self.b),2,2));dl=np.zeros_like(g);dh=np.zeros_like(g)
                    for i,j,w in pairs:
                        g+=w*product(now[i],now[j])
                        s=(change[i]+change[j])/2;v=(change[i]-change[j])/2
                        dl+=w*product(s,s);dh+=w*product(v,v)
                    g=(g+g.swapaxes(1,2))/2
                    lower,upper=g-dl,g+dh
                    l,_=spectra(lower);_,u=spectra(upper)
                    la,ua=spectra(g);actual_high=max(actual_high,float(np.max(ua)))
                    actual_low=min(actual_low,float(np.min(la)))
                    for sign,field,M in ((1,u-1.,upper),(-1,1.-l,lower)):
                        site=int(np.argmax(field));score=float(field[site])
                        if sign==1 and score>high:
                            high=score;worst[0]=(e,cell,k,self.mesh.label(site))
                        if sign==-1 and 1.-score<low:
                            low=1.-score;worst[1]=(e,cell,k,self.mesh.label(site))
                        if not need_rows:continue
                        _,V=np.linalg.eigh(M[site]);v=V[:,1 if sign==1 else 0]
                        B=v@self.b[site]
                        # d/d control_j of each polarization term, mapped back
                        # from the subdivided controls to the four original nodes.
                        J=np.zeros((4,len(B),3));a=A[:,site];changed=now[:,site]
                        for i,j,w in pairs:
                            cs=(C[i]+C[j])/2;cd=(C[i]-C[j])/2
                            if sign==1:
                                s=v@((changed[i]+changed[j])/2)
                                z=v@((a[i]-a[j])/2)
                                plus,minus=cs[:,None]*s,cd[:,None]*z
                            else:
                                z=v@((changed[i]-changed[j])/2)
                                s=v@((a[i]+a[j])/2)
                                plus,minus=cd[:,None]*z,cs[:,None]*s
                            J+=2*w*(plus-minus)[:,None,:]*B[None,:,None]
                        rows.append((score,e,sign,J))
        rows.sort(key=lambda x:x[0],reverse=True)
        # Always retain both spectral sides per cell when they become competitive.
        return dict(upper=high+1.,lower=low,actual_upper=actual_high,actual_lower=actual_low,
                    error=max(high,1.-low),witness=worst),rows

def gradient_step(table,gram,physical,peaks,trial,trust,envelope):
    nr,nc,_=table.shape;size=nr*nc*3
    row_ids=[];cols=[];data=[];rhs=[]
    def append(k,y,e,J):
        r=len(rhs)
        j=np.arange(3*e*nc*3,(3*e+4)*nc*3)
        g=J.reshape(-1)
        # Linearize at the actual trial, keeping the affine offset.
        rhs.append(float((-y+g@trial.ravel()[j])/peaks[k]))
        f=np.flatnonzero(g)
        row_ids.extend([r]*(len(f)+1));cols.extend(j[f].tolist()+[size+k])
        data.extend((g[f]/peaks[k]).tolist()+[-1.])
    for score,e,sign,J,at in gram:
        # Rows from previous separation points have a stored origin intercept.
        append(0 if sign==1 else 3,score+float(np.sum(J*(trial[3*e:3*e+4]-at))),e,J)
    for k,y,e,h,J in physical:
        if k not in (1,2):continue
        temporal=weights(h)
        g=temporal[:,None,None]*J[None]
        # Physical rows remain first derivatives at the received current table.
        append(k,y+float(np.sum(g*trial[3*e:3*e+4])),e,g)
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
