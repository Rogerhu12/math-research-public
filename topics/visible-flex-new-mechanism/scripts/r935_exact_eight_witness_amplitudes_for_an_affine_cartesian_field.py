"""Exact terminal O(3) and early marked-distance tests on the finite stored eight-witness position field."""
from fractions import Fraction as Q
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,MARKS


def dot(x,y):return sum(a*b for a,b in zip(x,y))


def determinant(M):
    if len(M)==1:return M[0][0]
    return sum((-1)**j*M[0][j]*determinant([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))


def features(W,x,y,z,canonical):
    def F(a):return Q.from_float(float(a))
    a=x/2;b=y/2;c=z/Q(257,500) if canonical else z*F(1./HEIGHT)
    row=[a,b,a*b,a*c,b*c,a*a,b*b,c*c]
    for f in ((1+c)/2,(1-c)/2):row.extend((f*a,f*b,f*(a*a-b*b),f*a*b))
    for cx,cy,cz,r in W.base.centers:
        inv=1/F(r)**2 if canonical else F(1./r**2)
        rr=(x-F(cx))**2+(y-F(cy))**2+(z-F(cz))**2
        row.append(max(Q(0),1-inv*rr)**4)
    factor=Q(3,10) if canonical else F(.3)
    return row+[1,c,x**3*factor,y**3*factor]


def davenport(C):
    tr=sum(C[j][j] for j in range(3))
    a=[C[2][1]-C[1][2],C[0][2]-C[2][0],C[1][0]-C[0][1]]
    return [[tr]+a]+[[a[i]]+[C[i][j]+C[j][i]-tr*(i==j) for j in range(3)] for i in range(3)]


def certificate(W,q,canonical=True):
    def F(a):return Q.from_float(float(a))
    h=Q(257,500) if canonical else F(HEIGHT);r=Q(6,5) if canonical else F(1.2)
    co=[[[F(c) for c in row] for row in group] for group in q.reshape(3,W.rank,3)]
    x=[];y=[];ideal=[]
    for e in (1,-1):
        for a,b in ((r,0),(0,r),(-r,0),(0,-r)):
            a,b=Q(a),Q(b)
            f=features(W,a,b,e*h,canonical);x.append([a,b,e*h]);ideal.append([-e*b,e*a,e*h])
            y.append([v+sum(w*row[i] for w,row in zip(f,co[0])) for i,v in enumerate(ideal[-1])])
    mu=[sum(row[i] for row in y)/8 for i in range(3)]
    y=[[row[j]-mu[j] for j in range(3)] for row in y]
    C=[[sum(v[i]*s[j] for v,s in zip(y,x))/8 for j in range(3)] for i in range(3)]
    K=davenport(C);vx=sum(dot(i,i) for i in x)/8;vy=sum(dot(v,v) for v in y)/8
    vv=sum(2*dot(v,ref)-dot(ref,ref) for v,ref in zip(y,ideal))/8
    threshold=Q(3,10)*Q(253,50)
    def signs(value):
        b=(vx+value-threshold**2)/2
        # Positive definiteness is sufficient; an exact zero leading minor remains unresolved here.
        ret=[]
        for sg in (-1,1):
            A=[[b*(i==j)+sg*K[i][j] for j in range(4)] for i in range(4)]
            minor=[determinant([row[:n] for row in A[:n]]) for n in range(1,5)]
            ret.append([int(d>0)-int(d<0) for d in minor])
        return ret
    real,affine=signs(vy),signs(vv)
    coords=[(Q(-59,50),Q(-13,100)),(Q(-41,50),Q(-13,100))] if canonical else [(F(a),F(b)) for a,b,*_ in MARKS[:2]]
    b0,b1=[features(W,a,b,-h,canonical) for a,b in coords]
    dx=coords[1][0]-coords[0][0]
    vel=[sum((s-r)*(p[k]+4*q[k]) for s,r,p,q in zip(b1,b0,co[0],co[1])) for k in range(3)]
    z0=dx*(dx*Q(1,2**20)+vel[0]);z1=z0-Q(14,1000)*vel[2]
    inferior,superior=sorted((2*z0,2*z1))
    return dict(witness_count=8,exact_terminal_both_chiralities=all(k>0 for row in real for k in row),
                supported_terminal_both_chiralities=all(k>0 for row in affine for k in row),
                target=str(threshold),actual_four_leading_minors_each_sign=real,affine_four_leading_minors_each_sign=affine,
                initial_mark_squared_distance_derivative_outward_interval=[str(inferior),str(superior)],
                initial_mark_derivative_strict=bool(inferior>0 or superior<0))
