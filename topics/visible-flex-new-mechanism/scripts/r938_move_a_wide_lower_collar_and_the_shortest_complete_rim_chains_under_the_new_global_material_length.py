"""Physically move short rim-to-rim chains and the lower shoulder collar on the admitted wide reference."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
from fractions import Fraction as Q
from flint import arb
import r938_couple_positive_angular_material_densities_and_true_horizontal_and_vertical_deformations_on_the_new_wide_lapse as joint
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import product,function
from r938_bound_registered_wide_rim_distances_by_material_paths_and_both_true_endpoint_tangent_planes import a,norm
P=joint.P

def relabel(F,q):
    # Rectangular scalar jet at the true forward angular label of the saved registered image.
    v=1/q[2];w=q[1]*v;U=F[2]*v;B=F[3:]-U*q[3:]
    return np.stack((F[0],F[1]-w*F[2],U,B[0]-2*w*B[1]+w*w*B[2],v*(B[1]-w*B[2]),v*v*B[2]))

def folded_bank(knots):
    knots=np.asarray(knots);t=np.r_[np.repeat(knots[0],3),knots,np.repeat(knots[-1],3)]
    return BSpline(t,np.eye(len(t)-4),3,extrapolate=False)

class Collar:
    def __init__(self,o):
        self.B=joint.bank(np.asarray(o['collar_knots']));self.A=folded_bank(o['sector_knots'])
        self.nr=self.B.c.shape[1];self.nu=self.A.c.shape[1];self.size=self.nr*self.nu;self.limit=o['collar_limit']
    def coefficients(self,oldX,x,phi):
        b=[np.nan_to_num(self.B(x[0],nu=k)) for k in range(3)]
        xx=function(x[:,:,None],*b)
        v=function(phi,np.sin(phi[0])**2,np.sin(2*phi[0]),2*np.cos(2*phi[0]))
        w=function(v[:,:,None],*[self.A(v[0],nu=k) for k in range(3)])
        G=product(xx[:,:,:,None],w[:,:,None,:]).reshape(6,len(x[0]),self.size)
        H=oldX.copy();H[:,:,2]=0
        return product(H[:,:,:,None],G[:,:,None,:]).transpose(3,0,1,2)

class Site:
    def __init__(self,body,fields,oldmaps,indices,material):
        self.fit=body;xk,uk=('t','u') if material else ('x','phi')
        ix,iu=indices;self.ts=fields[xk][ix];self.angles=fields[uk][iu];self.shape=(len(ix),len(iu))
        data=fields['material' if material else 'physical'][:,ix][:,:,iu]
        self.F=data;flat=data.reshape(6,-1,3)
        if material:
            m=oldmaps['maps'][ix][:,:,:,iu]
            q=fields['material_angle'][:,ix][:,:,iu].reshape(6,-1)
            x,p=[relabel(m[:,j].transpose(1,0,2).reshape(6,-1),q) for j in range(2)]
            self.order=float(q[2].min())
        else:
            t,u=np.meshgrid(self.ts,self.angles,indexing='ij')
            x=np.zeros((6,t.size));p=np.zeros_like(x);x[0]=t.ravel();p[0]=u.ravel();x[1]=1;p[2]=1
            self.order=1.
        self.basis=body.coefficients(flat,x,p).reshape((body.size,6)+self.shape+(3,))
    def field(self,c):return self.F+np.tensordot(c,self.basis,axes=1)
    def jacobian(self):return self.order

def chains(site,c,levels,r,clearance=0.):
    # Search an explicit finite family of chains on the actual physical image.
    # If reach>=r, each edge supplies an intrinsic upper bound on the closed surface.
    pts=site.field(c)[0];rows=np.unique([np.argmin(abs(site.ts-v)) for v in levels])
    if len(rows)<4 or rows[0]!=0 or rows[-1]!=len(site.ts)-1:raise ValueError('Incomplete set of radial anchors')
    n=pts.shape[1];score=np.zeros(n);parents=[]
    for i,j in zip(rows,rows[1:]):
        d=cdist(pts[i],pts[j])+2*clearance
        edge=np.full_like(d,np.inf);ok=d<1.92*r
        edge[ok]=2*r*np.arcsin(d[ok]/(2*r))
        total=score[:,None]+edge;par=np.argmin(total,axis=0)
        score=total[par,np.arange(n)];parents.append(par)
    z=[]
    for j in np.argsort(score):
        if not np.isfinite(score[j]):continue
        path=[int(j)]
        for par in parents[::-1]:path.append(int(par[path[-1]]))
        z.append((float(score[j]),np.column_stack((rows,path[::-1]))))
    if not z:raise ValueError('No short-edge chain spans the two hard curves')
    return z

def exact_chain(site,c,levels):
    r=a(Q(277,1000));goal=a(Q(1374,1000))*(1-a(Q(1,1000000))).sqrt()
    cloud=site.field(c)[0];paths=chains(site,c,levels,float(r.mid()));best=None
    for _,p in paths[:min(8,len(paths))]:
        X=cloud[p[:,0],p[:,1]]
        edges=[norm([a(Q(float(yy))-Q(float(xx))) for xx,yy in zip(v,w)]) for v,w in zip(X,X[1:])]
        def upper(delta):
            z=[(d+2*a(delta))/(2*r) for d in edges]
            if not all(h<1 for h in z):return None
            return sum((2*r*h.asin() for h in z),arb(0)).upper()
        up=upper(Q(0))
        if up is None:continue
        low,high=Q(0),Q(1,4)
        if up<goal:
            for _ in range(30):
                m=(low+high)/2;q=upper(m)
                if q is not None and q<goal:low=m
                else:high=m
        rank=(low,-float(up))
        if best is None or rank>best[0]:
            best=rank,dict(points=X.tolist(),indices=p.tolist(),upper=str(up),target_lower=str(goal.lower()),
                           strict=bool(up<goal),uniform_position_tolerance=str(low),lower_gap=str((goal-up).lower()))
    return best[1]

def direction(W,M,c,hard,k0,prof,state,stage,levels):
    _,sp=P.old.stats(W,c,hard,k0,True);F,C,rows,balls,r=sp
    _,data=P.old.metric(M,c,prof,state,True);e,D=data;e=e.ravel();D=D.reshape(-1,len(c));n=len(c);A=[];b=[]
    def add(v,j,fam):
        mat=np.zeros((len(v),n+4));mat[:,:n]=j;mat[:,n+fam]=-1;A.append(mat);b.append(-np.asarray(v))
    v,j=zip(*rows);add(v,np.stack(j),0)
    if balls:
        v,j=zip(*balls);add(1+6*np.array(v),6*np.stack(j),1)
    for sig in (-1,1):
        ids=np.argsort(-sig*e)[:max(100,len(e)//13)];add(sig*e[ids],sig*D[ids],2)
    pts=W.field(c)[0];ds=W.basis[:,0]
    pathset=chains(W,c,levels,.277)
    for val,p in pathset:
        t,u=p.T;X=pts[t,u];D1=np.diff(X,axis=0);d=np.linalg.norm(D1,axis=1)
        unit=D1/np.maximum(d,1e-16)[:,None];variation=np.diff(ds[:,t,u],axis=1)
        jac=np.einsum('li,kli,l->k',unit,variation,1/np.sqrt(1-(d/.554)**2))
        add([1-val/1.374],[-jac/1.374],3)
    trust=stage['trust'];T=P.diam.trust_rows(F,C,trust,stage['trust_rows']);T=np.pad(T,((0,0),(0,4)))
    A.extend((T,-T));b.extend((np.ones(len(T)),np.ones(len(T))))
    lim=stage['step'];bound=W.fit.limit
    sol=linprog(np.r_[np.zeros(n),stage['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                bounds=[(max(-lim,-bound-v),min(lim,bound-v)) for v in c]+[(0,None),(1,None),(0,None),(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    dx=sol.x[:n];jets,factor=P.diam.fit.trust(F,np.tensordot(dx,C,axes=1),trust)
    return dx*factor,dict(shortest=pathset[0][0],chain_count=len(pathset),rows=sum(map(len,b)),epigraph=sol.x[-4:].tolist(),
                           trust_scale=float(factor),physical_six_change=jets)
