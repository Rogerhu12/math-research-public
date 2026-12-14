"""New material-amplitude continuation from the actual B endpoint, at its fixed initial metric."""
import itertools
import json
import sys

import numpy as np
from numpy.polynomial.chebyshev import chebvander, chebder, chebval
from scipy.interpolate import BPoly, BSpline
from scipy.linalg import cho_factor, cho_solve
from flint import ctx
import coupled as src


def coefficients(time, side, nodes, sources, spectral):
    endpoint = (0, 0) if time == 0 else (-1, -1)
    knots = src.yk if side else src.xk
    raw = (src.V0 if side else src.U0)[endpoint].copy()
    if not side:
        alpha, beta = src.seam
        old = src.V0[endpoint][-1]
        raw[-1, 0], raw[-1, 1], raw[-1, 2] = old[0], alpha*old[1], alpha**2*old[2]+beta*old[1]
    basis = BPoly.from_derivatives(knots, raw)
    coeffs = np.zeros((3,len(nodes),max(128,max(2*q[1] for q in sources)),3))
    for d in range(3):
        coeffs[d,:,:26,:] = basis(nodes,nu=d)
    for (component, mode), poly in spectral.items():
        for d in range(3):
            coeffs[d,:,mode,component] += np.array([float(poly(src.q(z))) for z in nodes])
            poly = poly.derivative()
    for knots, slots, values in sources:
        xs = np.array([float(k) for k in knots])
        b = BSpline(np.r_[[xs[0]]*5,xs,[xs[-1]]*5],np.array([[float(v) for v in row] for row in values]),5)
        for d in range(3):
            additions = b(nodes,nu=d).reshape(len(nodes),3,slots)
            for comp in range(3):
                start = int(comp != 2)
                coeffs[d,:,start:2*slots:2,comp] += additions[:,comp,:]
    return coeffs


def material_grid(side, fine):
    # The disk pole is omitted from the regular-frame numerical check.
    # Include every radial range and every material mirror with separate grids.
    knots=src.yk if side else src.xk
    count=(79 if side else 135) if fine else (42 if side else 68)
    z=(np.arange(count)+(.31 if fine else .67))/count
    z=np.r_[0,z,1.] if not side else np.r_[.00032,z,1.]
    nodes=np.interp(z,np.linspace(0.,1.,len(knots)),knots)
    n=112 if fine else 54
    angles=np.pi/2*np.r_[0,(np.arange(n)+(.21 if fine else .62))/n,1.]
    return nodes,angles


def jets(coeff, angles):
    modes=np.arange(coeff.shape[2])
    a=modes[:,None]*angles
    trig=[(np.cos(a),-modes[:,None]*np.sin(a),-modes[:,None]**2*np.cos(a)),
          (np.sin(a),modes[:,None]*np.cos(a),-modes[:,None]**2*np.sin(a))]
    out=[]
    for dr,da in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        v=np.stack([coeff[dr,:,:,i]@trig[int(i==1)][da] for i in range(3)],axis=2)
        out.append(v.reshape(-1,3))
    return np.stack(out)


def restore():
    ctx.prec=640
    source_tables=src.load_inputs()
    grids=[[],[]]; material=[[],[]]
    for ti,t in enumerate((0.,1.)):
        fields=src.raw_layers(t,False)
        for side in (0,1):
            sources=[src.shape(side,*e) for e in fields]
            spec=src.spectral_position(side,t,source_tables)
            for fine in (0,1):
                nodes,angles=material_grid(side,fine)
                result=jets(coefficients(t,side,nodes,sources,spec),angles)
                grids[fine].append(result)
                if not ti:
                    rr,aa=np.meshgrid(nodes,angles,indexing='ij')
                    material[fine].append(np.array([np.full(rr.size,side),rr.ravel(),aa.ravel()]).T)
    out=[]
    for fine in (0,1):
        p=grids[fine]
        out.append((np.concatenate(p[:2],axis=1),np.concatenate(p[2:],axis=1),np.concatenate(material[fine])))
    return out


def dot(a,b):
    return np.einsum('ij,ij->i',a,b)


def invariants(Y,H):
    u,v=Y[1:3]
    e,f,g=dot(H[1],H[1]),dot(H[1],H[2]),dot(H[2],H[2])
    b=f/e; w=np.sqrt(g-f*b); root=np.sqrt(e)
    U=u/root[:,None];V=(v-u*b[:,None])/w[:,None]
    X=np.stack((dot(U,U)-1,dot(U,V),dot(V,V)-1))
    e0,f0,g0=dot(u,u),dot(u,v),dot(v,v)
    N=np.cross(u,v);N/=np.sqrt(dot(N,N))[:,None]
    a,d,c=[dot(N,k) for k in Y[3:]]
    det=e0*g0-f0*f0
    tr=(a*g0-2*d*f0+c*e0)/det;K=(a*c-d*d)/det
    k=np.abs(tr)/2+np.sqrt(np.maximum(tr*tr/4-K,0.))
    price=np.abs((X[0]+X[2])/2)+np.hypot((X[0]-X[2])/2,X[1])
    return X,price,k,(root,b,w,U,V)


def scalar_basis(Y,terms):
    # Entire Cartesian polynomials guarantee sewing at both chart boundaries.
    scale=np.array([1.82,1.82,1.82])
    out=[]
    largest=max(max(word) for word in terms)
    for dim in range(3):
        x=Y[0,:,dim]/scale[dim]
        polys=[chebvander(x,largest)]
        for k in (1,2):
            t=[chebval(x,chebder(row,m=k))/scale[dim]**k for row in np.eye(largest+1)]
            polys.append(np.array(t).T)
        a,b,c=polys;Xu,Xv,Xuu,Xuv,Xvv=[z[:,dim,None] for z in Y[1:]]
        out.append([a,b*Xu,b*Xv,c*Xu**2+b*Xuu,c*Xu*Xv+b*Xuv,c*Xv**2+b*Xvv])
    def product(P,Q):
        a,b,c,d,e,f=P;g,h,i,j,k,l=Q
        return [a*g,b*g+a*h,c*g+a*i,d*g+2*b*h+a*j,e*g+b*i+c*h+a*k,f*g+2*c*i+a*l]
    mats=[]
    for ids in terms:
        block=[[v[:,i] for v in field] for field,i in zip(out,ids)]
        mats.append(product(product(*block[:2]),block[2]))
    return np.moveaxis(np.array(mats),0,-1)


def prepare(H,Y,mat,order):
    groups=[]
    for d in range(3):
        words=[z for z in itertools.product(range(order+1),repeat=3)
               if sum(z)<=order and all(z[j]%2==int(d==j) for j in range(3))]
        groups.append(scalar_basis(Y,words))
    baseline=Y[0]-H[0]
    dist=np.sqrt(dot(baseline,baseline))
    # Require an appreciable height on both poses. This excludes the waist itself.
    inside=(np.minimum(np.abs(Y[0,:,2]),np.abs(H[0,:,2]))>.24)
    marked=np.argmax(np.where(inside,dist,-1))
    return groups,int(marked)


def apply(Y,groups,co):
    X=Y.copy()
    for j,(F,c) in enumerate(zip(groups,np.split(co,np.cumsum([a.shape[2] for a in groups])[:-1]))):
        X[:,:,j]+=F@c
    return X


def report(H,X,mark,mat):
    e,p,k,frame=invariants(X,H)
    d=np.linalg.norm(X[0]-H[0],axis=1)
    return dict(peak_ppm=1.e6*float(p.max()),rms_ppm=1.e6*float(np.sqrt(np.mean(p*p))),
        max_focal=float(k.max()),label=mat[mark].tolist(),marked=float(d[mark]),
        all_displacement=float(d.max()),global_arg=mat[np.argmax(d)].tolist(),focal_arg=mat[np.argmax(k)].tolist())


def solve(coarse,fine,order):
    H,Y,ma=coarse;Hf,Yf,mf=fine
    groups,mark=prepare(H,Y,ma,order)
    groupsf,_=prepare(Hf,Yf,mf,order)
    # One actual material label is kept for the entire coarse solve.
    side,radius,angle=ma[mark]
    score=(mf[:,0]-side)**2*100+(mf[:,1]-radius)**2+(mf[:,2]-angle)**2
    fm=int(np.argmin(score))
    size=sum(a.shape[2] for a in groups)
    co=np.zeros(size);d0=(Y[0,mark]-H[0,mark])
    n=d0/np.linalg.norm(d0)
    load=np.concatenate([n[j]*v[0,mark] for j,v in enumerate(groups)])
    def design(frame):
        root,b,w,U,V=frame
        js=[[],[],[]]
        for j,M in enumerate(groups):
            s=M[1]/root[:,None];t=(M[2]-M[1]*b[:,None])/w[:,None]
            for a,v in zip(js,[2*U[:,j,None]*s,U[:,j,None]*t+V[:,j,None]*s,2*V[:,j,None]*t]):
                a.append(v)
        return [np.concatenate(z,axis=1) for z in js]
    seed=report(Hf,Yf,fm,mf)
    print('B_TRUE_SEED',order,json.dumps(seed),flush=True)
    print('WAIST_AXIS',float(H[0,0,0]),float(Y[0,0,0]),flush=True)
    assert abs(H[0,0,0]-1.37513238863)<1e-7 and abs(Y[0,0,0]-.71013240555)<1e-7
    assert np.all(np.isfinite(Yf)) and seed['peak_ppm']<.05
    print('FIXED_MATERIAL_LABEL',ma[mark].tolist(),'INITIAL_AND_SEED',H[0,mark].tolist(),Y[0,mark].tolist(),flush=True)
    for goal in (.00025,.00075,.002,.005,.012,.030,.065):
        for it in range(5):
            Z=apply(Y,groups,co)
            R,p,k,frame=invariants(Z,H);J=design(frame)
            weight=.15+(np.minimum(1.,p/max(p.max(),1e-9))**3)
            G=sum(j.T@(j*weight[:,None]) for j in (J[0],np.sqrt(2)*J[1],J[2]))
            rhs=-sum(j.T@(v*weight) for j,v in zip(J,(R[0],2*R[1],R[2])))
            diag=1/np.maximum(np.sqrt(G.diagonal()),1.e-6)
            M=G*diag[:,None]*diag[None,:]
            mat=cho_factor(M+np.eye(size)*1.e-12,check_finite=False)
            base=diag*cho_solve(mat,diag*rhs)
            dir=diag*cho_solve(mat,diag*load)
            step=base+dir*((goal-load@(co+base))/(load@dir))
            choices=[1.] if it==0 else [0.,.2,.6,1.]
            price=[]
            for h in choices:
                W=apply(Y,groups,co+h*step);_,pk,cur,_=invariants(W,H)
                price.append(pk.max()+.02*np.sqrt(np.mean(pk**2))+.5*max(0.,cur.max()*.330694-1)**2)
            co=co+choices[int(np.argmin(price))]*step
        print('B_REAL_CONTINUATION',order,goal,'GRID',json.dumps(report(H,apply(Y,groups,co),mark,ma)),
            'INDEPENDENT_NEAREST_LABEL',json.dumps(report(Hf,apply(Yf,groupsf,co),fm,mf)),flush=True)
        print('CHEBYSHEV_COEFFICIENTS',order,goal,json.dumps(co.tolist()),flush=True)
    return co


if __name__=='__main__':
    coarse,fine=restore()
    solve(coarse,fine,int(sys.argv[1]))
