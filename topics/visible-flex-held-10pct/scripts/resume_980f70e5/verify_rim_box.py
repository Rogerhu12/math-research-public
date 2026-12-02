"""Verify exact primal/dual optimality of two physical slope subproblems at the cloud strong center."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path

import numpy as np


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def solve(matrix,rhs):
    n=len(rhs)
    M=[list(row)+[v] for row,v in zip(matrix,rhs,strict=True)]
    assert all(len(r)==n+1 for r in M)
    for i in range(n):
        pivot=next(k for k in range(i,n) if M[k][i]);M[i],M[pivot]=M[pivot],M[i]
        for k in range(i+1,n):
            if M[k][i]:
                ratio=M[k][i]/M[i][i]
                M[k][i:]=[v-ratio*w for v,w in zip(M[k][i:],M[i][i:],strict=True)]
    x=[F(0)]*n
    for i in reversed(range(n)):
        x[i]=(M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1,n)))/M[i][i]
    return x


def verify(A,b,g,G,face):
    n=len(g);m=len(b)
    assert len(face)==n and set(face)<={-1,0,1}
    free=[j for j,s in enumerate(face) if not s]
    assert len(free)==m-1
    M=[[row[j] for j in free]+[sum(v*s for v,s in zip(row,face,strict=True))] for row in A]
    v=solve(M,[-z for z in b]);t=v[-1];assert t>0
    x=[s*t for s in face]
    for j,u in zip(free,v[:-1],strict=True):x[j]=u
    assert max(map(abs,x))==t
    assert all(sum(a*u for a,u in zip(row,x,strict=True))==-z for row,z in zip(A,b,strict=True))
    y=solve(zip(*M,strict=True),[F(0)]*(m-1)+[F(1)])
    adj=[sum(y[i]*A[i][j] for i in range(m)) for j in range(n)]
    assert all(not w or s*w>0 for s,w in zip(face,adj,strict=True))
    assert sum(map(abs,adj))==1 and -sum(v*z for v,z in zip(y,b,strict=True))==t
    new_G=G+sum(u*v for u,v in zip(x,g,strict=True));assert new_G>G>F('.2990')
    return dict(minimum_control_norm_arithmetic_sha256=hashlib.sha256(str(t).encode()).hexdigest(),
                optimum_lower=math.nextafter(float(t),-math.inf),optimum_upper=math.nextafter(float(t),math.inf),
                predicted_G_lower=math.nextafter(float(new_G),-math.inf),predicted_G_upper=math.nextafter(float(new_G),math.inf),
                free_columns=free, primal_slope_residual_exact=0,adjoint_l1_norm_exact=1,dual_gap_exact=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('columns','certificate','out'):parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();c=json.loads(a.certificate.read_text());r=json.loads((a.columns/'receipt.json').read_text());p=a.columns/'macro-columns.npz'
    assert c['source_columns']==sha(p)==r['guard_and_column_packet'] and c['source_receipt']==sha(a.columns/'receipt.json')
    assert r['field']==c['source_field'] and r['metric']==c['source_metric'] and r['true_cut']==c['true_cut']
    with np.load(p) as z:
        assert z['field'].item()==r['field'] and z['metric'].item()==r['metric'] and z['inner_boundary'].item()==r['true_cut']
        assert z['nonlinear_deep'].item()
        m=len(z['physical_H']);rows=[2*m,*range(m)];assert m==32
        scales=list(map(lambda x:F(float.fromhex(x)),c['control_scales_hex']));assert len(scales)==45 and min(scales)>0
        hi,lo=z['actual_shoulder_values'],z['value'];jh,jl=z['actual_shoulder_jacobian'],z['Jphysical'];D=z['columns']
        b=[F(hi[i])-F(lo[i]) for i in rows]
        A=[[(w*s) for w,s in zip([-F(v) for v in D[i]]+[F(v)-F(u) for v,u in zip(jh[i],jl[i],strict=True)],scales,strict=True)] for i in rows]
        g=[F(0)]*13+[F(v)*s for v,s in zip(z['support_gap_height_jacobian'],scales[13:],strict=True)]
    report=dict(field=r['field'],metric=r['metric'],cut=r['true_cut'],columns=sha(p),certificate=sha(a.certificate),cases={})
    for key,face in c['signed_active_coordinates'].items():
        count=1+int(key)//2;report['cases'][key]=verify(A[:count],b[:count],g,F(r['actual_G']),face)
    report['scope']='Exact optima for the listed physical slope rows of this stored finite Jacobian. Both optimizers strictly increase the stored affine material witness. Nonlinear fields and spectral or shape guards require their own verification.'
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report['cases']))


if __name__=='__main__':main()
