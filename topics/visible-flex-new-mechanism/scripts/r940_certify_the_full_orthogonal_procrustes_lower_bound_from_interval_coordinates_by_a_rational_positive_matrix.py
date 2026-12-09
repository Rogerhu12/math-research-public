"""Bound the full O(3) Procrustes minimum on rationally enclosed material endpoints."""
from fractions import Fraction as Q

import numpy as np


def product(A, B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]


def inverse_spd(T):
    second_minor = T[0][0]*T[1][1]-T[1][0]*T[0][1]
    rows = [cross(T[(i+1)%3],T[(i+2)%3]) for i in range(3)]
    d = sum(x*y for x,y in zip(T[0],rows[0]))
    if T[0][0] <= 0 or second_minor <= 0 or d <= 0 or T != list(map(list,zip(*T))):
        raise ArithmeticError("the nuclear-norm upper certificate needs a positive symmetric matrix")
    return [[x/d for x in col] for col in zip(*rows)]


def nuclear_upper(C):
    # ||C||_* <= .5 tr(T + T^{-1} C^TC) for every SPD T. The measured
    # singular frame only suggests T. The actual bound is entirely rational.
    B = product(list(zip(*C)),C)
    V,s,W = np.linalg.svd(np.asarray(C,dtype=float))
    del V
    eps = max(1.,s.max())*1.e-11
    D = 2**55
    U = np.round(((W.T*(s+eps))@W)*D).astype(object)
    T = [[Q(int(U[min(i,j),max(i,j)]),D) for j in range(3)] for i in range(3)]
    try:
        S = inverse_spd(T)
    except ArithmeticError:
        k = max(Q(1,D),sum(abs(C[i][j]) for i in range(3) for j in range(3)))
        T = [[k if i==j else Q(0) for j in range(3)] for i in range(3)]
        S = inverse_spd(T)
    upper = sum(T[i][i]+sum(S[i][j]*B[j][i] for j in range(3)) for i in range(3))/2
    return upper,T


def certified_score(points, numerators, denominator, root):
    w = [Q(int(x),int(denominator)) for x in numerators]
    if min(w)<0 or sum(w)!=1 or len(points)!=2 or any(len(p)!=len(w) for p in points):
        raise ArithmeticError("the enclosed points and rational probability weights must correspond")
    centered, spreads, errors = [],[],[]
    for positions in points:
        centers,side = [],[]
        for item in positions:
            box = [(Q(a),Q(b)) for a,b in item["center_box"]]
            if len(box)!=3 or any(b<a for a,b in box) or Q(item["euclidean_error"])<0:
                raise ValueError("invalid true world point box or error radius")
            centers.append([(a+b)/2 for a,b in box])
            side.append(Q(item["euclidean_error"])+root(sum((b-a)**2 for a,b in box))[1]/2)
        mean = [sum(q*x[i] for q,x in zip(w,centers)) for i in range(3)]
        centered.append([[v-c for v,c in zip(x,mean)] for x in centers])
        spreads.append(sum(q*sum(v*v for v in x) for q,x in zip(w,centered[-1])))
        errors.append(root(sum(q*e*e for q,e in zip(w,side)))[1])
    x,y = centered
    covariance = [[sum(q*a[i]*b[j] for a,b,q in zip(x,y,w)) for j in range(3)] for i in range(3)]
    upper, certificate = nuclear_upper(covariance)
    rms = root(max(Q(0),sum(spreads)-2*upper))[0]
    return dict(delta_material_lower=str(max(Q(0),rms-sum(errors))),
                rational_rms_at_box_centers_lower=str(rms),weighted_position_errors=list(map(str,errors)),
                nuclear_norm_upper=str(upper),positive_definite_certificate=[list(map(str,row)) for row in certificate])
