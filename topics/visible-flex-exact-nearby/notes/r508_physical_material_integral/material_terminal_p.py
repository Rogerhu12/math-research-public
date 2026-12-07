"""Compare whole material terminal matrices under meridian p-refinement."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import solve, svd, svdvals

from material_terminal_design import Meridian, Stream, grid
from material_terminal_full import FullSymbols


class PolynomialMeridian(Meridian):
    def __init__(self, m, degree):
        super().__init__(m)
        x, self.weights = leggauss(degree + 1)
        self.nodes = (1+x)/2
        self.weights *= .5
        v = legvander(x, degree)
        self.val = np.column_stack([1-self.nodes, self.nodes] +
            [(v[:,k]-v[:,k-2])/(2*k-1) for k in range(2,degree+1)])
        self.der = np.column_stack([-np.ones(len(x)), np.ones(len(x))] +
            [2*v[:,k-1] for k in range(2,degree+1)])

    def element(self, stream, l, r):
        width = r-l
        n = self.m+1
        p = self.val.shape[1]
        blocks = [[0 for _ in range(p)] for _ in range(p)]
        rhs = [0 for _ in range(p)]
        for node, weight, a, b in zip(self.nodes, self.weights, self.der, self.val):
            d,s,v,fp,fv = self.forms(stream,l+width*node)
            for i in range(p):
                rhs[i] = rhs[i] + weight*(a[i]*fp+width*b[i]*fv)
                for j in range(i,p):
                    blocks[i][j] = blocks[i][j] - weight*(
                        a[i]*a[j]/width*d+a[i]*b[j]*s+
                        b[i]*a[j]*s.T+width*b[i]*b[j]*v)
        # Eliminate one full angular block at a time. The first two traces
        # are the endpoint values; all remaining basis functions vanish there.
        for k in range(p-1,1,-1):
            piv = solve(blocks[k][k], np.column_stack(
                [blocks[j][k].T for j in range(k)]+[rhs[k]]),
                assume_a='sym',check_finite=False)
            for i in range(k):
                rhs[i] -= blocks[i][k] @ piv[:,k*n:]
                for j in range(i,k):
                    blocks[i][j] -= blocks[i][k] @ piv[:,j*n:(j+1)*n]
        return blocks[0][0],blocks[0][1],blocks[1][1],rhs[0],rhs[1]


def matrix(area,m,degree,spacing,outer):
    left,right = grid(Stream(area),spacing,outer)
    meridian = PolynomialMeridian(m,degree)
    times = np.unique(np.concatenate([min(l,r)+abs(r-l)*meridian.nodes
        for points in (left,right) for l,r in zip(points,points[1:])]))
    full = FullSymbols(area,times,2*m+1,4096)
    result = meridian.close(meridian.half(full,left,False),meridian.half(full,right,True))
    return meridian.terminal,result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('area',type=Path)
    p.add_argument('--m',type=int,default=354)
    p.add_argument('--model',action='append',required=True,help='degree,core spacing,outer spacing')
    args = p.parse_args()
    previous = None
    for spec in args.model:
        degree,spacing,outer = spec.split(',')
        mat,result = matrix(args.area,args.m,int(degree),float(spacing),float(outer))
        row = dict(model=spec,m=args.m,minimum=result['minimum'],lastFive=result['lastFive'],
                   fieldMinimum=result['fieldMinimum'],unitaryDefect=result['unitaryDefect'])
        if previous is not None:
            delta = mat-previous
            left,_,right = svd(mat,check_finite=False)
            row.update(difference=float(svdvals(delta,check_finite=False)[0]),
                       rightResidual=float(np.linalg.norm(delta @ right[-1].conj())),
                       leftResidual=float(np.linalg.norm(left[:,-1].conj() @ delta)))
        print(json.dumps(row),flush=True)
        previous = mat
