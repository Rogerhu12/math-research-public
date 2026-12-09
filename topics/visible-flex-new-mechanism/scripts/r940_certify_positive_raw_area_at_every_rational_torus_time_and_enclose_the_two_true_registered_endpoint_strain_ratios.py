"""Certify positive area for every time of the rational torus models.

Only one regular spatial point per time is needed. The tested world
fields, translations, rotations and spatial B-spline derivatives are
evaluated exactly over the rationals before a time-polynomial Bernstein
certificate. Endpoint relative strain uses the true enclosed scale.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial
from functools import lru_cache
import json
import numpy as np
from scipy.ndimage import map_coordinates
from flint import arb,ctx

WORLD='five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz'
FRAMES='integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz'
CHANGED='positive_pairwise_aligned_torus_and_actual_curvature_reserved_world_bows.npz'
LIM=[F(0),F(1,4),F(1,2),F(3,4),F(1)]
FVAL=[4*v*(1-v) for v in LIM]
fpoly=[F(0),F(4),F(-4)]
def add(a,b):
    m=max(len(a),len(b));return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(m)]
def mul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return r
def sc(a,z):return [x*z for x in a]
def lag(k):
    p=[F(1)]
    for j in range(5):
        if j!=k:p=sc(mul(p,[-LIM[j],F(1)]),1/(LIM[k]-LIM[j]))
    return p
LAG=list(map(lag,range(5)))
def ar(x):return arb(x.numerator)/x.denominator
@lru_cache(maxsize=None)
def axis(q,n,d):
    nt=(q%1)*n;i=nt.numerator//nt.denominator;u=nt-i
    return [((i+r)%n,sum((-1)**j*comb(6,j)*(u+3-r-j)**(5-d) for j in range(4-r))*n**d/factorial(5-d)) for r in range(-2,4)]
def at(C,pt,den,order=(0,0),shift=(0,0)):
    x=axis(pt[0],C.shape[0],order[0]);y=axis(pt[1],C.shape[1],order[1])
    out=[]
    for k in range(C.shape[-1]):
        out.append(sum(aa*bb*int(C[(i+shift[0])%C.shape[0],(j+shift[1])%C.shape[1],k]) for i,aa in x for j,bb in y)/den)
    return np.array(out,object)
def rotation(q):
    x,y,z,w=map(int,q);D=sum(v*v for v in (x,y,z,w))
    return np.array([[F(v,D) for v in row] for row in [[w*w+x*x-y*y-z*z,2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),w*w-x*x+y*y-z*z,2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),w*w-x*x-y*y+z*z]]],object)
def av(C,den):return np.array([F(sum(map(int,C[:,:,k].ravel())),den*C.shape[0]*C.shape[1]) for k in range(3)],object)
class Coeff:
    def __init__(self,raw,den,sv=None,qq=None):
        self.C=raw;self.den=den;self.sv=np.zeros((5,2),int) if sv is None else sv
        self.rot=[np.eye(3,dtype=int) if qq is None else rotation(q) for q in (range(5) if qq is None else qq)]
        self.cc=[np.zeros(3,int) if qq is None else av(c,den) for c in raw]
    def jet(self,k,q,shift=(0,0)):
        out=[]
        for i,o in enumerate(((0,0),(1,0),(0,1))):
            a=at(self.C[k],q,self.den,o,tuple(self.sv[k]+shift))
            out.append((a-self.cc[k] if i==0 else a)@self.rot[k])
        return np.asarray(out,object)

def entire(J,d):
    v0,dx,dy=d;D=add([F(1)],sc(fpoly,v0));DD=[sc(fpoly,dx),sc(fpoly,dy)]
    NN=[]
    for h in range(3):
        u=[]
        for k in range(3):
            p=[]
            for a in range(5):
                z=(1+v0*FVAL[a])*J[a,h,k]
                if h:z+=d[h]*FVAL[a]*J[a,0,k]
                p=add(p,sc(LAG[a],z))
            u.append(p)
        NN.append(u)
    return D,DD,NN

def pair(J,B,d):
    # N=D(A+f*B)+v(1+eta)(C-A); eta=d/32.
    z,dx,dy=[g/32 for g in d];D=[F(1),z];DD=[[F(0),dx],[F(0),dy]];NN=[]
    for h in range(3):
        row=[]
        for k in range(3):
            val=mul(D,add([J[0,h,k]],sc(fpoly,B[h,k])))
            val=add(val,[F(0),(1+z)*(J[1,h,k]-J[0,h,k])])
            if h:
                dd=(dx,dy)[h-1]
                val=add(val,mul(DD[h-1],add([J[0,0,k]],sc(fpoly,B[0,k]))))
                val=add(val,[F(0),dd*(J[1,0,k]-J[0,0,k])])
            row.append(val)
        NN.append(row)
    return D,DD,NN
def bern(p,n):
    return [sum(F(comb(i,k),comb(n,k))*p[k] for k in range(min(i,len(p)-1)+1)) for i in range(n+1)]
def split(p):
    a=[];b=[];p=list(p)
    while len(p)>1:
        a.append(p[0]);b.append(p[-1]);p=[(x+y)/2 for x,y in zip(p[:-1],p[1:])]
    return a+p,p+b[::-1]
def normal(D,DD,NN):
    X=[[add(mul(D,NN[h+1][k]),sc(mul(DD[h],NN[0][k]),-1)) for k in range(3)] for h in range(2)]
    cross=[add(mul(X[0][(k+1)%3],X[1][(k+2)%3]),sc(mul(X[0][(k+2)%3],X[1][(k+1)%3]),-1)) for k in range(3)]
    n=max(len(p) for p in cross)-1
    return [bern(p,n) for p in cross]
def bound(panel,dm):
    def rec(p,depth):
        v=max(max(min(c),-max(c)) for c in p)
        if v>0:return v/dm**4,1
        if depth==14:return F(0),0
        s=list(zip(*map(split,p)));l,k=rec(s[0],depth+1);r,h=rec(s[1],depth+1)
        return min(l,r),k+h
    return rec(panel,0)
def full(world,frames,coeff):
    R=world['controls'];den=int(world['denominator']);dC=world['material_weight_controls'][:,:,None]
    names=('rational_world','co_moving_quartic','co_moving_positive_plain_pairs','co_moving_positive_corrected_pairs')
    vals={n:[] for n in names};leaves={n:0 for n in names}
    qlist=[(F(1,8),F(3,8)),(F(5,8),F(1,4)),(F(5,16),F(7,8))]
    for j in range(len(world['time'])-1):
        C=R[4*j:4*j+5]
        for name in names:
            m=Coeff(C,den) if name==names[0] else Coeff(C,den,frames['shift'][j],frames['quaternion'][j])
            for slot in (range(4) if name in names[2:] else [-1]):
                best=F(0);num=0
                for q in qlist:
                    d=[at(dC,q,2**20,o)[0] for o in ((0,0),(1,0),(0,1))]
                    if slot<0:
                        J=np.array([m.jet(k,q) for k in range(5)],object)
                        D,DD,N=entire(J,d);dm=1+max(F(0),d[0])
                    else:
                        J=np.array([m.jet(k,q) for k in (slot,slot+1)]);M=(J[0]+J[1])/2;B=np.zeros(M.shape,object)
                        for a,di in zip(coeff['control'][j,slot] if name==names[3] else (0,0,0),[(2,0),(0,2),(2,2)]):
                            if a:
                                U=(m.jet(slot,q,di)+m.jet(slot+1,q,di)+m.jet(slot,q,tuple(-v for v in di))+m.jet(slot+1,q,tuple(-v for v in di)))/2
                                B=B+F(float(a))*(U-2*M)
                        D,DD,N=pair(J,B,d);dm=1+max(F(0),d[0]/32)
                    best,num=bound(normal(D,DD,N),dm)
                    if best>0:break
                if not best>0:raise ArithmeticError(('indeterminate time witness',name,j,slot))
                vals[name].append(best);leaves[name]+=num
    return {name:dict(covered_segments=len(v),exact_positive_time_leaves=leaves[name],minimum_spatial_jacobian_absolute_component=str(ar(min(v)).lower())) for name,v in vals.items()}

def endpoint(world,proof):
    from geometry import Basis
    den=int(world['denominator']);cs=world['controls'][[0,-1]];shape=cs.shape[1:3];idx=np.indices((101,113)).reshape(2,-1).T
    q=(idx+np.array([.416,.723]))/[101,113];B=Basis(q,*shape,1)
    TT=[B.jets(c.astype(float)/den)[:,1:3] for c in cs];GG=[a@a.transpose(0,2,1) for a in TT]
    sl,su=map(arb,proof['all_records'][-1]['full_scale']);out=[]
    for k,direc in [(0,'terminal_over_initial'),(1,'initial_over_terminal')]:
        P=np.linalg.inv(np.linalg.cholesky(GG[k]));e,v=np.linalg.eigh(P@GG[1-k]@P.transpose(0,2,1));i=int(np.argmax(e[:,1]))
        V=P[i].T@v[i,:,1];V=[F(float(z)) for z in V];xp=[F(float(y)) for y in q[i]]
        sq=[]
        for c in cs:
            W=V[0]*at(c,xp,den,(1,0))+V[1]*at(c,xp,den,(0,1));sq.append(W@W)
        ratio=sl**2*ar(sq[1]/sq[0]) if k==0 else ar(sq[0]/sq[1])/su**2
        eps=(ratio-1)/(ratio+1)
        out.append(dict(direction=direc,point=q[i].tolist(),dyadic_tangent=[float(y) for y in V],relative_eigenvalue_ratio_lower=str(ratio.lower()),fixed_registration_any_SPD_epsilon_lower=str(eps.lower())))
    return out
def full_endpoint_immersion(w):
    from forward_bounds import I,Spline,stack,normlast
    from certify_complete_areas_and_material_motion import ai,convolution,values
    den=int(w['denominator']);out=[]
    for j in (0,-1):
        C=I(w['controls'][j].astype(float))/den;n,m=C.l.shape[:2];surf=Spline(C)
        for sub in (1,2,4,8,16):
            H=surf.H;ex=(I(H[0][0])/n+I(H[0][1])/m)/(2*sub);ey=(I(H[0][1])/n+I(H[1][1])/m)/(2*sub)
            err=normlast(stack([ex,ey]));lowest=np.inf
            for a in range(sub):
                z=ar(F(2*a+1,2*sub));x=convolution(C,0,values(z,n,1));u=convolution(C,0,values(z,n,0))
                for b in range(sub):
                    y=ar(F(2*b+1,2*sub));T=convolution(x,1,values(y,m,0));S=convolution(u,1,values(y,m,1))
                    N=stack([T[...,(k+1)%3]*S[...,(k+2)%3]-T[...,(k+2)%3]*S[...,(k+1)%3] for k in range(3)])
                    v=normlast(N)/normlast(stack([normlast(T),normlast(S)]))-err
                    lowest=min(lowest,float(v.l.min()))
            if lowest>0:break
        if not lowest>0:raise ArithmeticError('endpoint immersion unclosed')
        out.append(dict(endpoint=j,material_subcells=n*m*sub**2,uniform_smallest_tangent_singular_value_lower=lowest))
    return out

def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=np.load(p/WORLD);f=np.load(p/FRAMES);c=np.load(p/CHANGED)
    a=full(w,f,c);e=endpoint(w,json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text()))
    rr=dict(whole_endpoint_immersions=full_endpoint_immersion(w),all_times_have_a_regular_material_point=a,exact_same_endpoint_registered_metric_gate=e,scope='Area normalization is well-defined for every t. One regular material point per time suffices for positive area, without any claim of a global immersion. The endpoint relative bound is for the specified material registration.')
    (out/'all_time_area_witnesses_and_fixed_material_endpoint_relative_strain_of_the_rational_physical_tori.json').write_text(json.dumps(rr,indent=2))
    print('rational-all-time-and-endpoint',rr,flush=True)
if __name__=='__main__':main()
