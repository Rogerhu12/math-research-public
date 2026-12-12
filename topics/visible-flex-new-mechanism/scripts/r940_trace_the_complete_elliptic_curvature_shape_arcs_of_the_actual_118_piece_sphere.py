"""Check whole-time elliptic shape injectivity from actual 2-jets, using the physical position chords."""
from math import comb,hypot
import json
import numpy as np
from flint import arb as A,arb_poly as Poly,arb_mat as Matrix
import r940_118_physical_source as src
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc

one=A(1);zero=A(0);sym=A(0,1)


def basis_on_ray(cfg,w,side,intercept,panels,degree):
    n=cfg['top'];theta=src.pi*side
    h=theta/(2*panels);x=intercept;y=zero;C=cfg['C']
    for i in range(panels):
        P,b=arc.tangent(w,(2*i+1)*h,h,degree)
        x+=C*h*(arc.integral(P[0],-one,one)+2*sym*b[0]);y+=C*h*(arc.integral(P[1],-one,one)+2*sym*b[1])
    waves=src.waves(theta,n,2,one);S=src.slope(theta,w,waves,2,one,C)
    terms=[[x,S[0][0],S[0][1]],[y,S[1][0],S[1][1]],S[2].copy(),S[3].copy(),[one,zero,zero]]
    terms[2][2]*=2;terms[3][2]*=2
    for m in range(1,n+1):
        for trig in (0,1):terms.append([waves[m][trig][0],waves[m][trig][1],2*waves[m][trig][2]])
    return Matrix(terms)


def material_jet(rows,i,v,angle,mesh):
    B=Matrix(rows[18*i:18*(i+1)])*angle
    t=(v-mesh[i])/(mesh[i+1]-mesh[i]);dw=mesh[i+1]-mesh[i]
    def field(d,k):
        xyz=[]
        for a in range(3):
            v=[B[6*a+h,k] for h in range(6)]
            for j in range(d):v=[(5-j)*(q-p)/dw for p,q in zip(v,v[1:])]
            xyz.append(sum(z*comb(5-d,j)*t**j*(one-t)**(5-d-j) for j,z in enumerate(v)))
        return xyz
    return [field(1,0),field(0,1),field(2,0),field(1,1),field(0,2)]


def combine(rows,weights):
    return [[sum(w*Y[j][a] for Y,w in zip(rows,weights)) for a in range(3)] for j in range(5)]


def polynomials(X,Y):
    J=[[Poly([x,y-x]) for x,y in zip(a,b)] for a,b in zip(X,Y)]
    n=[J[0][j-2]*J[1][j-1]-J[0][j-1]*J[1][j-2] for j in range(3)]
    return tuple(sum((v*s for v,s in zip(n,d)),Poly([])) for d in J[2:])


def bern(P,d):
    return [sum(P[k]*A(comb(i,k))/comb(d,k) for k in range(i+1)) for i in range(d+1)]


def float_window(z):
    lo=np.nextafter(float(z.lower()),-np.inf);hi=np.nextafter(float(z.upper()),np.inf)
    if not (src.exact(lo)<z and z<src.exact(hi)):raise ArithmeticError('outward float bounds failed')
    return lo,hi


def make_cell(P,a,b):
    L,M,E=[arc.transformed(z,a,b-a) for z in P]
    den=bern(L,3);det=bern(L*E-M*M,6)
    if not (all(v>0 for v in den) or all(v<0 for v in den)) or not all(v>0 for v in det):return None
    # A rational Bernstein curve with same-sign weights stays inside the convex hull of these control points.
    U=[z/v for z,v in zip(bern(M,3),den)];V=[z/v for z,v in zip(bern(E,3),den)]
    x=np.array([[*float_window(u),*float_window(v)] for u,v in zip(U,V)])
    dx=bern(M.derivative()*L-M*L.derivative(),5);dy=bern(E.derivative()*L-E*L.derivative(),5)
    D=np.array([[*float_window(u),*float_window(v)] for u,v in zip(dx,dy)])
    return (x,D)


def projections(a,c):
    # Input boxes are outward. Final projection is outward by a relative roundoff safety bound.
    v=np.column_stack((a[:,0 if c[0]>=0 else 1]*c[0]+a[:,2 if c[1]>=0 else 3]*c[1],
                       a[:,1 if c[0]>=0 else 0]*c[0]+a[:,3 if c[1]>=0 else 2]*c[1]))
    loss=8*np.finfo(float).eps*(np.max(abs(a[:,:2]))*abs(c[0])+np.max(abs(a[:,2:]))*abs(c[1]))+1e-300
    return v[:,0].min()-loss,v[:,1].max()+loss


def middle(b):
    return np.column_stack(((b[:,0]+b[:,1])/2,(b[:,2]+b[:,3])/2))


def monotone(cells):
    D=np.vstack([q[1] for q in cells]);directions=middle(D)
    normals=directions/np.maximum(1e-290,np.linalg.norm(directions,axis=1))[:,None]
    for v in (normals.mean(axis=0),*normals):
        if projections(D,v)[0]>0:return True
    return False


def disjoint(A,B):
    P,Q=A[0],B[0]
    if P[:,1].max()<Q[:,0].min() or Q[:,1].max()<P[:,0].min() or P[:,3].max()<Q[:,2].min() or Q[:,3].max()<P[:,2].min():return True
    p=middle(P);q=middle(Q);d=[p.mean(axis=0)-q.mean(axis=0)]
    for V in (p,q):
        for j in range(4):
            for k in range(j):
                u=V[j]-V[k];d.append([u[1],-u[0]])
    for v in d:
        f=projections(P,v);g=projections(Q,v)
        if f[1]<g[0] or g[1]<f[0]:return True
    return False


def inspect(polys,split):
    C=[make_cell(P,A(j)/split,A(j+1)/split) for P in polys for j in range(split)]
    elliptic=all(v is not None for v in C)
    if not elliptic:return dict(elliptic=False,bad_elliptic=sum(v is None for v in C))
    if monotone(C):return dict(elliptic=True,injective=True,uniform_projection=True)
    bad_local=[i for i in range(len(C)-1) if not monotone(C[i:i+2])]
    bad=[]
    for i in range(len(C)):
        for j in range(i+2,len(C)):
            if not disjoint(C[i],C[j]):bad.append((i,j))
    return dict(elliptic=True,injective=not bad_local and not bad,uniform_projection=False,
                unresolved_adjacent=bad_local,pairs=len(bad),first_pairs=bad[:12])


def run(c,cfg,V,n,K,shared,rows,out):
    src.waist_k=shared;table=[src.bernstein(cfg,v[n:],K).tolist() for v in V]
    rays=[A(j)/q for j,q in c['symbol_angles']];full=rows+[w[::-1] for w in rows[-2::-1]]
    cache=[arc.angle_data(v[:n],c['panels'],c['degree'],cfg['C'])[1] for v in V]
    result=[]
    for a,theta in enumerate(rays):
        angles=[basis_on_ray(cfg,v[:n],theta,cache[i],c['panels'],c['degree']) for i,v in enumerate(V)]
        for rr in c['symbol_latitudes']:
            v=A(str(rr));i=next(i for i in range(len(cfg['mesh'])-1) if cfg['mesh'][i]<v and v<cfg['mesh'][i+1])
            control=[material_jet(t,i,v,g,cfg['mesh']) for t,g in zip(table,angles)]
            nodes=[combine(control,w) for w in full];P=[polynomials(x,y) for x,y in zip(nodes,nodes[1:])]
            data=inspect(P,c['curve_subdivision']);data.update(latitude=rr,angular_pi=c['symbol_angles'][a])
            result.append(data);print('TRUE POSITIVE SHAPE CURVE',json.dumps(data),flush=True)
            (out/'actual-elliptic-shape-arcs-on-all-118-temporal-segments.json').write_text(json.dumps(result,indent=2))
