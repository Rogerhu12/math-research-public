"""Define a new rational C2 spatial torus from a fixed measured 48-phase table.
Integer arithmetic proves the two displacements and the fixed-label Gram floor.
Every retained spatial/time sheet is an explicit polynomial image.
"""
import json
import math
import pathlib
import numpy as np
from scipy.linalg import eigh
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist, squareform

Q=2**38
D=400*Q
U=10**7
C=np.array([[20,0,0],[20,4,0],[20,8,1],[20,-8,1],[20,-4,0],[20,0,0]],dtype=np.int64)
MARKS=[1160,2696]


def centered(a,axis):
    return (np.roll(a,-1,axis=axis)-np.roll(a,1,axis=axis))/2


def source_jets(six):
    n,m=six.shape[:2]
    j=np.zeros((n,m,3,3,3))
    for a,b,index in [(0,0,0),(1,0,1),(0,1,2),(2,0,3),(1,1,4),(0,2,5)]:
        j[:,:,a,b]=six[:,:,index]/(n**a*m**b)
    j[:,:,2,1]=centered(j[:,:,2,0],1)
    j[:,:,1,2]=centered(j[:,:,0,2],0)
    j[:,:,2,2]=(centered(j[:,:,2,1],1)+centered(j[:,:,1,2],0))/2
    assert np.max(abs(j))<16.
    return np.rint(Q*j).astype(np.int64)


def control(j):
    # Each coefficient is less than 16*Q*(20+8+1)^2 <2^63.
    n,m=j.shape[:2];out=np.empty((n,m,6,6,3),dtype=np.int64)
    for i in range(6):
        for k in range(6):
            jet=np.roll(j,(-int(i>=3),-int(k>=3)),axis=(0,1))
            out[:,:,i,k]=np.einsum('a,b,ijabd->ijd',C[i],C[k],jet)
    return out


def boundary_checks(p):
    worst=0
    for axis,paxis in [(0,2),(1,3)]:
        for order in range(3):
            s=np.diff(p,n=order,axis=paxis)
            right=np.take(s,-1,axis=paxis)
            next_left=np.roll(np.take(s,0,axis=paxis),-1,axis)
            worst=max(worst,int(np.max(abs(right-next_left))))
    return worst


def updiv(n,d):
    return -(-int(n)//int(d))


def norm_bounds(v,denominator):
    v=list(map(int,v));n=sum(x*x for x in v)*U**2
    root=math.isqrt(n)
    return root//denominator,updiv(root+(root*root<n),denominator)


def endpoint_facts(p,j):
    X=j[:,:,0,0]
    q=(X*10**5)//Q
    assert max(np.ptp(q.reshape(-1,3),axis=0))<2000000
    q=q.reshape(-1,3);diam2=0;pair=None
    for a in range(0,len(q),128):
        dis=q[a:a+128,None]-q[None]
        s=np.sum(dis*dis,axis=-1)
        t=np.unravel_index(s.argmax(),s.shape)
        if int(s[t])>diam2:
            diam2=int(s[t]);pair=[int(a+t[0]),int(t[1])]
    # Each XYZ point floors individually by <1/1e5, hence pair error <2 sqrt(3)/1e5.
    v=X.reshape(-1,3)
    dlo=norm_bounds(v[pair[0]]-v[pair[1]],Q)[0]
    upper_grid=math.isqrt(diam2*100**2)+1+347
    delta=0
    for a in range(6):
        for b in range(6):
            corners=(5-a)*(5-b)*p[:,:,0,0]+a*(5-b)*p[:,:,5,0]+(5-a)*b*p[:,:,0,5]+a*b*p[:,:,5,5]
            diff=25*p[:,:,a,b]-corners
            delta=max(delta,int(np.sum(abs(diff),axis=-1).max()))
    e=updiv(delta*U,25*D)
    lo,hi=norm_bounds(v[MARKS[0]]-v[MARKS[1]],Q)
    return dict(grid_diameter_lower=dlo,grid_diameter_upper=upper_grid,
        control_to_bilinear_error=e,whole_diameter_upper=upper_grid+2*e,
        marked_chord=[lo,hi],grid_pair=pair,unit=U)


def strict_common_metric(jets):
    a,b=17,23
    T=[]
    for t in [0,22]:
        j=jets[t][a,b]
        T.append(np.array([j[1,0],j[0,1]],dtype=np.int64))
    G=[s.astype(float)@s.astype(float).T for s in T]
    e,A=eigh(G[1],G[0])
    idx=int(np.argmax(abs(np.log(e))))
    v=A[:,idx]/max(abs(A[:,idx]))
    vi=np.rint(10**7*v).astype(np.int64)
    sq=[]
    for t in T:
        product=[sum(int(vi[k])*int(t[k,d]) for k in range(2)) for d in range(3)]
        sq.append(sum(k*k for k in product))
    low,high=sorted(sq)
    return dict(label=[a,b],clock=[0,22],integer_direction=vi.tolist(),
        lower_relative_numerator=str(high-low),lower_relative_denominator=str(high+low),
        rounded_down_per_billion=(10**9*(high-low))//(high+low))


def unsigned_rank(p,q):
    # Every coordinate of either derivative lies between extrema of its two
    # endpoint nets. Use exact integer interval products with Python bigint.
    # Scale all derivative intervals outwards to 1e-5 before multiplication.
    data=[]
    for ax in (2,3):
        a=5*np.diff(p,axis=ax);b=5*np.diff(q,axis=ax)
        lo=np.minimum(a.min(axis=(2,3)),b.min(axis=(2,3)))
        hi=np.maximum(a.max(axis=(2,3)),b.max(axis=(2,3)))
        # D is large. Directed lo/hi using integer ratio D/2^20 exactly.
        scale=D//(2**20);assert scale*(2**20)==D
        lo=lo//scale;hi=-((-hi)//scale)
        assert max(abs(lo).max(),abs(hi).max())<10**8
        data.append((lo,hi))
    (al,au),(bl,bu)=data
    def product(i,j):
        v=np.stack([al[:,:,i]*bl[:,:,j],al[:,:,i]*bu[:,:,j],au[:,:,i]*bl[:,:,j],au[:,:,i]*bu[:,:,j]])
        return v.min(0),v.max(0)
    good=np.zeros(al.shape[:2],bool)
    for i,j in [(1,2),(2,0),(0,1)]:
        x,X=product(i,j);y,Y=product(j,i)
        good|=(x>Y)|(X<y)
    return good


def exact_rank_box(block):
    data=[]
    for axis in (1,2):
        derivative=np.diff(block,axis=axis)
        data.append((derivative.min(axis=(0,1,2)),derivative.max(axis=(0,1,2))))
    (al,au),(bl,bu)=data
    def pr(i,j):
        pts=[x*y for x in (al[i],au[i]) for y in (bl[j],bu[j])]
        return min(pts),max(pts)
    for i,j in [(0,1),(1,2),(2,0)]:
        x,X=pr(i,j);y,Y=pr(j,i)
        if x>Y or X<y:return True
    return False


def bisect_net(net,axis):
    rows=np.moveaxis(net,axis,0)
    degree=len(rows)-1;left=[];right=[]
    for i in range(degree+1):
        factor=2**(degree-i)
        left.append(factor*rows[0]);right.append(factor*rows[-1])
        rows=rows[:-1]+rows[1:]
    return [np.moveaxis(np.stack(child),0,axis) for child in [left,right[::-1]]]


def resolve_rank(block,depth=0):
    if exact_rank_box(block):return True
    if depth==12:return False
    return all(resolve_rank(c,depth+1) for c in bisect_net(block, [1,2,0][depth%3]))


def basis_degree(d):
    # Bernstein weights at the midpoint times 2^d exactly.
    return [math.comb(d,i) for i in range(d+1)]


def eval_local(p,aa,bb):
    # Raw rational midpoint of partial derivatives in local patch coordinates.
    x=np.diff(np.diff(p.astype(object),n=aa,axis=0),n=bb,axis=1)
    wa=basis_degree(5-aa);wb=basis_degree(5-bb)
    fa=math.factorial(5)//math.factorial(5-aa)
    fb=math.factorial(5)//math.factorial(5-bb)
    v=sum((wa[i]*wb[j]*x[i,j] for i in range(len(wa)) for j in range(len(wb))),np.zeros(3,dtype=object))
    # A single common denominator D*1024 for 0-, 1- and 2-derivatives.
    return v*fa*fb*2**(aa+bb)


def sample_mid_focal(p,q):
    # Uses both actual phase endpoints. Only the candidate locator is float.
    ctl=(p.astype(float)+q.astype(float))/(2*D)
    ww=[]
    for aa,bb in [(1,0),(0,1),(2,0),(1,1),(0,2)]:
        x=np.diff(np.diff(ctl,n=aa,axis=2),n=bb,axis=3)
        a=np.array(basis_degree(5-aa))/2**(5-aa)
        b=np.array(basis_degree(5-bb))/2**(5-bb)
        fac=math.factorial(5)**2//(math.factorial(5-aa)*math.factorial(5-bb))
        ww.append(fac*np.einsum('i,j,abijd->abd',a,b,x))
    T=np.stack(ww[:2],axis=-2)
    N=np.cross(ww[0],ww[1]);N/=np.linalg.norm(N,axis=-1)[...,None]
    B=np.stack(ww[2:],axis=-2)
    S=np.einsum('...id,...d->...i',B,N)[...,[0,1,1,2]].reshape(*N.shape[:2],2,2)
    inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    k,v=np.linalg.eigh(inv@S@inv.swapaxes(-1,-2))
    i,j,o=np.unravel_index(abs(k).argmax(),k.shape)
    direction=inv[i,j].T@v[i,j,:,o]
    vv=np.rint(10**6*direction/max(abs(direction))).astype(np.int64)
    return (int(i),int(j)),vv,float(1/abs(k[i,j,o]))


def check_focal(p,q,i,j,vi,dmin):
    # Integer midpoint, so all derivative numerators share K=2*D*1024.
    P=p[i,j]+q[i,j]
    a,b,c,d,e=[eval_local(P,v,w) for v,w in [(1,0),(0,1),(2,0),(1,1),(0,2)]]
    z,w=map(int,vi);T=z*a+w*b;B=z*z*c+2*z*w*d+w*w*e
    N=np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dtype=object);S=int(N@B)
    K=2*D*1024
    # Compare r=D0_lower/10 to the actual directional focal radius.
    lhs=(dmin*K*S)**2
    rhs=(10*U)**2*int(N@N)*int(T@T)**2
    return dict(direction=list(map(int,vi)),positive_strict_witness=lhs>rhs,
        lhs=str(lhs),rhs=str(rhs),material_midpoints=[i,j],radius_numerator=dmin,
        radius_denominator=10*U)


def main():
    saved=next(pathlib.Path('.').rglob('registered-world-and-analytic-free-fiber-metric-on-the-whole-torus.npz'))
    z=np.load(saved);data=z['six'][:48]
    jets=[source_jets(w) for w in data]
    pp=control(jets[0]);first=endpoint_facts(pp,jets[0])
    seams=boundary_checks(pp);unresolved=[];witness=None;min_float=100.
    for i in range(47):
        qq=control(jets[i+1]);seams=max(seams,boundary_checks(qq))
        good=unsigned_rank(pp,qq)
        for a,b in zip(*np.where(~good)):
            if not resolve_rank(np.stack((pp[a,b],qq[a,b])).astype(object)):
                unresolved.append([i,int(a),int(b)])
        (a,b),vi,rf=sample_mid_focal(pp,qq)
        if rf<min_float:
            min_float=rf
            witness=check_focal(pp,qq,a,b,vi,first['grid_diameter_lower'])
            witness['phase_segment']=i
        pp=qq
    assert seams==0
    last=endpoint_facts(pp,jets[-1])
    mark_lower=(last['marked_chord'][0]-first['marked_chord'][1])//2
    if mark_lower<0:mark_lower=(first['marked_chord'][0]-last['marked_chord'][1])//2
    result=dict(source_artifact=16154075392,source_unit=Q,endpoint_unit=U,
        time_knots=48,spatial_patches=96*32,seam_mismatch=seams,total_spacetime_patches=47*96*32,
        unresolved_rank=len(unresolved),endpoints=[first,last],
        marked_displacement_lower=mark_lower,image_displacement_lower=(last['grid_diameter_lower']-first['whole_diameter_upper'])//2,
        macro_surplus_lower=mark_lower-updiv(3*first['whole_diameter_upper'],10),
        fixed_material_gram_floor=strict_common_metric(jets),smallest_sampled_focal_radius=min_float,
        integer_focal_check=witness)
    np.savez_compressed('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz',
        J=np.array(jets,dtype=np.int64),rank_unresolved=np.array(unresolved,dtype=np.int32).reshape(-1,3),
        spatial_denominator=Q,control_denominator=D,clock_numerator=np.arange(48),clock_denominator=80)
    with open('exact-cropped-biquintic-torus-geometry-and-metric-witnesses.json','w') as f:json.dump(result,f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
