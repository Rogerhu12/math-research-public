"""Directed Gauss-sheet constraints for polynomial Hamiltonians of one actual closed torus.
The original rational torus is read as published; no time interpolation is rerun.
"""
import json,pathlib,time,math
import numpy as np
from scipy.linalg import qr
from flint import arb, ctx
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body
ctx.prec=200


def monomials(degree):
    # Restriction to |n|=1 uses z^2=1-x^2-y^2. Remove three linear
    # potentials whose complete frame rotation is a spatial rigid motion.
    return [(a,b,c) for c in (0,1) for a in range(degree+1)
            for b in range(degree+1-a-c) if a+b+c!=1]


def native(J):
    t=J[:,[1,0],[0,1]]/body.Q
    dd=J[:,[2,1,0],[0,1,2]]/body.Q
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    ii=(dd@n[...,None])[...,0][:,[0,1,1,2]].reshape(-1,2,2)
    du=np.linalg.solve(t@t.swapaxes(1,2),t)
    shape=du.swapaxes(1,2)@ii@du
    return n,shape


def multi(n,e):
    return n[:,0]**e[0]*n[:,1]**e[1]*n[:,2]**e[2]


def mat(n,S,mons):
    tr=np.trace(S,axis1=1,axis2=2);cols=[]
    for powers in mons:
        a=np.array(powers)
        val=(1-a.sum())*multi(n,a)*tr
        for i in range(3):
            for j in range(3):
                f=a[i]*(a[j]-(i==j))
                if f:
                    m=a.copy();m[i]-=1;m[j]-=1
                    val+=f*S[:,i,j]*multi(n,m)
        cols.append(val)
    return np.array(cols).T


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]


def jet(row):
    def v(i,j):return [arb(int(e))/body.Q for e in row[i,j]]
    a,b=v(1,0),v(0,1)
    c=cross(a,b);len2=dot(c,c);n=[z/len2.sqrt() for z in c]
    g,k,h=dot(a,a),dot(b,b),dot(a,b)
    du=[[(k*a[i]-h*b[i])/len2 for i in range(3)],
        [(g*b[i]-h*a[i])/len2 for i in range(3)]]
    ii=[[dot(n,v(2,0)),dot(n,v(1,1))],[dot(n,v(1,1)),dot(n,v(0,2))]]
    S=[[sum(du[x][i]*ii[x][y]*du[y][j] for x in range(2) for y in range(2))
          for j in range(3)] for i in range(3)]
    return n,S


def directed_row(data,mons):
    n,S=data;tr=sum(S[i][i] for i in range(3));d=max(map(sum,mons))
    vals=[[x**j for j in range(d+1)] for x in n]
    def at(a):return vals[0][a[0]]*vals[1][a[1]]*vals[2][a[2]]
    res=[]
    for p in mons:
        z=(1-sum(p))*tr*at(p)
        for i in range(3):
            for j in range(3):
                m=p[i]*(p[j]-(i==j))
                if m:
                    q=list(p);q[i]-=1;q[j]-=1;z+=m*S[i][j]*at(q)
        res.append(z)
    return res


def inv_cert(J,rows,mons,cache):
    n=len(rows);M=[];den=2**58
    for i in rows:
        if int(i) not in cache:cache[int(i)]=jet(J[i])
        row=directed_row(cache[int(i)],mons);line=[]
        for a in row:
            # A binary64 conversion proposes the nearest dyadic; the
            # independent arb comparison certifies its full error afterwards.
            q=int(round(float(a)*den));line.append(q)
        M.append(line)
    # Convert to coarser pointwise error per column using exact Arb comparison.
    err=np.zeros(n,dtype=object)
    for i,rowidx in enumerate(rows):
        row=directed_row(cache[int(rowidx)],mons)
        for j,(a,q) in enumerate(zip(row,M[i])):
            e=max(1,int(err[j]))
            while not (abs(a*den-q)<e):
                e*=2
            err[j]=e
    matq=np.asarray(M,dtype=object)
    raw=np.asarray(M,dtype=float)/den
    inv=np.linalg.inv(raw)
    R=2**44;B=np.array([[int(round(float(u)*R)) for u in b] for b in inv],dtype=object)
    residual=np.eye(n,dtype=object)*(den*R)-B@matq
    numer=np.sum(abs(residual),axis=1)+np.sum(abs(B),axis=1)*int(err.sum())
    upper=max(map(int,numer))
    # If ||I-BA||∞<1, every monomial coefficient in these nonrigid
    # potentials is forced to zero when every sampled normal curl is zero.
    return dict(verified=upper<den*R,degree=max(map(sum,mons)),size=n,
        row_material_ids=rows.tolist(),numerator=str(upper),denominator=str(den*R),
        bound_float=upper/(den*R),coefficient_error_numerators=list(map(int,err)),
        approximate_condition=float(np.linalg.cond(raw)))


def main():
    start=time.monotonic();file=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    data=np.load(file);J=data['J'][0].reshape(-1,3,3,3)
    n,S=native(J);allres=[];cache={}
    for degree in [3,6,9,12,15]:
        mons=monomials(degree);M=mat(n,S,mons)
        scale=np.linalg.norm(M,axis=0);assert np.min(scale)>0.
        ids=qr((M/scale).T,mode='economic',pivoting=True)[2][:len(mons)]
        r=inv_cert(J,ids,mons,cache);allres.append(r)
        print('rank',degree,r['size'],r['bound_float'],r['verified'],flush=True)
    result=dict(object='certified rational C2 torus at h=0, all 96x32 original knots',
        degree_and_sizes=[[r['degree'],r['size'],r['verified'],r['bound_float']] for r in allres],
        largest_directed_degree=max([r['degree'] for r in allres if r['verified']],default=0),
        seconds=time.monotonic()-start)
    with open('rational-rank-witnesses-for-integrable-hamiltonian-gauss-lifts-on-the-initial-closed-torus.json','w') as fp:
        json.dump(dict(result=result,certificates=allres),fp)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
