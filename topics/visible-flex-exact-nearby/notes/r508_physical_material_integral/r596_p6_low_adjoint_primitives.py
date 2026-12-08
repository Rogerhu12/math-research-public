"""Two P6 meridional adjoints with signed continuous primitive complements."""
import sys, json
from pathlib import Path
from material_terminal_moments import Bank
from material_terminal_directed_rayleigh import wave
from r508_material_scalar import Ball, ballstack
from r596_selected_meridian_adjoint import digest, dot, gauss10
from r596_full_wave_low_adjoints import legendre_transform, transform

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from fractions import Fraction as Q

def mass_matrices():
    # N0,N1 are the two traces. N_k' is P_{k-1} for k >= 2.
    a = [[Q(0) for _ in range(7)] for _ in range(7)]
    b = [[Q(0) for _ in range(7)] for _ in range(7)]
    a[0][:2] = [Q(1, 2), Q(-1, 2)]
    a[1][:2] = [Q(1, 2), Q(1, 2)]
    b[0][0], b[1][0] = Q(-1, 2), Q(1, 2)
    for k in range(2, 7):
        a[k][k], a[k][k-2] = Q(1, 2*k-1), Q(-1, 2*k-1)
        b[k][k-1] = Q(1)
    def gram(tab):
        return np.array([[float(sum(Q(2, 2*k+1)*tab[i][k]*tab[j][k]
                                    for k in range(7)))
                          for j in range(7)] for i in range(7)])
    return gram(a), gram(b)

def dual(nodes, loads, radii):
    """loads and radii have shape (elements,7,47,2), with cosine masses included."""
    h = np.diff(nodes)
    n = len(h)
    assert n == len(loads) and loads.shape == radii.shape == (n, 7, 47, 2)
    assert np.all(h > 0) and np.all(radii >= 0)
    mom, grad = mass_matrices()
    idx = np.column_stack([6*np.arange(n), 6*np.arange(1,n+1),
                           *(6*np.arange(n)+k for k in range(1,6))])
    cols = np.broadcast_to(idx[:,None,:], (n,7,7)).reshape(-1)
    rows = np.broadcast_to(idx[:,:,None], (n,7,7)).reshape(-1)
    totals = np.zeros(2)
    uncertainty = np.zeros(2)
    for j in range(47):
        mass = .5 if j else 1.
        hmass = h*mass*(1+9*j*j)/2.
        hgrad = 2*mass/h
        part_m, part_g = hmass[:,None,None]*mom, hgrad[:,None,None]*grad
        cell = part_m+part_g
        gram = coo_matrix((cell.reshape(-1), (rows,cols)), shape=(6*n+1,6*n+1)).tocsc()
        dgram = coo_matrix(((np.abs(part_m)+np.abs(part_g)).reshape(-1),
                            (rows,cols)), shape=gram.shape).tocsr()
        rhs = np.zeros((6*n+1,2))
        err = np.zeros_like(rhs)
        np.add.at(rhs, idx, loads[:,:,j,:])
        np.add.at(err, idx, radii[:,:,j,:]+4e-16*np.abs(loads[:,:,j,:]))
        x = splu(gram).solve(rhs)
        # Up to two elements meet each node. Every row has <=13 entries.
        # Subtractions of neighboring binary64 nodes are exact by Sterbenz,
        # or rounded once; the 8e-14 entrywise term also covers this rounding.
        defect = np.abs(rhs-gram@x)
        defect += err + 8e-14*(dgram@np.abs(x)+np.abs(rhs))
        # Interior coordinates are derivative Legendre coefficients. Errors on
        # traces can be bounded in the one-dimensional endpoint Riesz metric.
        # A point trace is at most sqrt(coth(length)) times the mode's H1 norm.
        # This fallback avoids magnifying the interpolation radii on tiny cells.
        trace_cost = np.sum(defect[::6],axis=0)*np.sqrt(1/(mass*np.sqrt(1+9*j*j)*np.tanh(np.sqrt(1+9*j*j)*(nodes[-1]-nodes[0]))))
        interior_sq = np.zeros(2)
        for k in range(1,6):
            local = defect[k::6]
            interior_sq += np.sum(local**2*h[:,None]*(2*k+1)/(4*mass),axis=0)
        # The five normalized Legendre coordinates are mutually orthogonal
        # in the physical time-derivative norm on each cell.
        defect_norm = (trace_cost+np.sqrt(interior_sq))*(1+1e-10)
        # x'Gx exact up to entrywise coefficient, dot and 7-term row roundoff.
        xg2 = np.sum(x*(gram@x), axis=0)
        cost = np.sum(np.abs(x)*(dgram@np.abs(x)), axis=0)
        xg2 += 1e-10*cost
        totals += np.maximum(0,xg2)
        uncertainty += defect_norm**2
    return (np.sqrt(totals)+np.sqrt(uncertainty))*(1+1e-10), np.sqrt(uncertainty)*(1+1e-10)

def flat(x,shape):
    return Ball(x.c.reshape(shape), np.broadcast_to(x.r,x.c.shape).reshape(shape))

def response(bank,cell,coeff,local,x,j,i,add,sub,sign,l,r):
    v,vt,va=wave(Ball(coeff),-Ball(coeff)*3*j[:,None],local(l,r),Ball(r)-l)
    a,b=bank.rows[cell][0][:2]
    u=local(a,b).at((slice(None),0,0)).at((slice(None),None))
    raw=bank.data(cell)
    even=[];odd=[]
    for ch in range(4):
        z=Ball(raw[3,ch])
        for k in (2,1,0):
            z=z*u+raw[k,ch]
        f=z.at((slice(None),add));g=z.at((slice(None),sub))
        if ch==1:g=g*sign
        even.append((f+g)/2);odd.append((f-g)/2)
    p=-(dot(even[0],vt)+dot(even[1],va))
    v=-dot(even[3],v)+(dot(odd[1],vt)-dot(odd[2],va))*(3*i[:,None])
    return p,v

def local_fields(C,V,ds,prefix):
    a=V.at(0)*ds/2
    primitive=[a+prefix,a]+[Ball(np.zeros((47,2))) for _ in range(9)]
    for k in range(1,10):
        term=V.at(k)*ds/(2*(2*k+1))
        primitive[k+1]=primitive[k+1]+term
        primitive[k-1]=primitive[k-1]-term
    return ballstack([(C.at(k) if k<10 else Ball(0.))-v
                      for k,v in enumerate(primitive)]),prefix+2*a

def connection(rule,parent):
    x=parent.at((slice(None),0,0))
    vals=[Ball(np.ones(10)),x]
    for k in range(2,6):
        vals.append(((2*k-1)*x*vals[-1]-(k-1)*vals[-2])/k)
    V=ballstack(vals); v=Ball(V.c.T,V.r.T)
    return dot(rule.at(slice(0,6)),v)

def price(root):
    mesh=next(root.rglob('nodes.npy'));val=mesh.with_name('values.npy')
    if digest(mesh)!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff' or digest(val)!='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad':
        raise ValueError('different literal tests')
    nodes=np.load(mesh);values=np.load(val,mmap_mode='r')
    bank=Bank(list((root/'bank').rglob('rows.bin')),next(root.rglob('ritz-clock.json')),
              next(root.rglob('directional-head.json')))
    i=np.arange(47);j=np.arange(355);nu=np.where(i,.5,1)
    add=i[:,None]+j;sub=abs(j-i[:,None]);sign=np.sign(j-i[:,None])
    x,w=gauss10();rule=legendre_transform(x,w)
    parts=sorted((json.loads(p.read_text())['first'],p.parent) for p in root.rglob('summary.json') if p.with_name('interiors.npy').exists())
    hashes=["21c7061eeb499b05e27398f5ae2251f95f035d70718b7196d305b93676003cf6","7f23e9a83c9115e425c6d9871d9e193a14b82bfa967eaf74fd84f0e5239032a3","8cdcff0e0bd799de28c018996f87c584abdbd222c97246e2b0acf745d85af842","afacbad32e67d04456d6f9d9bfb3ecff099aa6f39cfd830dc7113e573d83fb6e","f205be6209691054933c4b6c59c4dba12dd03d014641ff7bfa242c5831b60c4e","8af432feee43807b772d99060daf1544f1e51dad3913c4e08e4e3e4bce3249cc","49cb08d85356d318122ed425f25aa00b4a50727b4a936b48d7e1a60265a85a4c","e9d897dbfa50d762ad07dc9bca0a7ad25cb27784ec7797421ae6fc1fcb728554"]
    if len(parts)!=8 or len(nodes)!=4120 or sum((p.stat().st_size>10) for p in (root/'bank').rglob('rows.bin'))!=24:
        raise ValueError('incomplete inputs')
    loads=np.empty((4119,7,47,2));radii=np.empty_like(loads);tail2=np.zeros((4119,47,2))
    cell=0;last=0
    for part,(start,d) in enumerate(parts):
        p=d/'interiors.npy';info=json.loads((d/'summary.json').read_text())
        if start!=last or digest(p)!=hashes[part] or info['interiorSha256']!=hashes[part]:raise ValueError('unverified interior')
        last=info['end'];inside=np.load(p,mmap_mode='r')
        for k in range(start,last):
            coeff=np.concatenate((values[k:k+2],inside[k-start]),axis=0)[:,:,[1,3]]
            l,r=nodes[k:k+2];left=l;H=Ball(r)-l
            mm=Ball(np.zeros((6,47,2)));prefix=Ball(np.zeros((47,2)));pieces=[]
            while left<r:
                a,b=bank.rows[cell][0][:2];right=min(r,b)
                if not a<=left<right:raise ValueError('missing or overlapping physical interval')
                ds=Ball(right)-left
                def local(a,b):
                    return ((Ball(left)-a)+(Ball(right)-b)+ds*x)/(Ball(b)-a)
                p,v=response(bank,cell,coeff,local,x,j,i,add,sub,sign,l,r)
                F,prefix=local_fields(transform(rule,p),transform(rule,v),ds,prefix)
                M=connection(rule,local(l,r));Mc=Ball(M.c.T,M.r.T)
                u=flat(F.at(slice(0,6))/(2*np.arange(6)[:,None,None]+1),(6,94))
                mm=mm+flat(dot(Mc,u),(6,47,2))*(ds/H)
                pieces.append((ds,M,F))
                if len(pieces)>2048:raise ValueError('unexpected common mesh')
                left=right
                if right==b:cell+=1
            # Any degree-five center works because the complementary derivative has six zero moments.
            selected=flat(Ball(mm.c*(2*np.arange(6)[:,None,None]+1)),(6,94))
            for ds,M,F in pieces:
                trial=flat(dot(M,selected),(6,47,2))
                dif=np.concatenate(((F.at(slice(0,6))-trial).mag(),F.at(slice(6,None)).mag()))
                tail2[k]+=ds.mag()*np.sum(dif*dif/(2*np.arange(11)[:,None,None]+1),axis=0)/nu[:,None]*(1+1e-10)
            I=ballstack([-mm.at(0),mm.at(0)+prefix,*[2*mm.at(n) for n in range(1,6)]])
            loads[k],radii[k]=I.c,I.r
        print('P6_ADJOINT_PART',last,flush=True)
    if cell!=len(bank.rows) or last!=4119:raise ValueError('incomplete physical-wave cover')
    for e,s,ac,mu in ((0,0,.225620999,.000035918233789),(-1,1,.143429934,.000004099098897)):
        c=values[e,:47,:][:,[1,3]]
        port=(ac*3*i*nu)[:,None]*c;port[0]-=mu*c[0]
        loads[e,s]+=port
        radii[e,s]+=4e-13*(abs(loads[e,s])+abs(port))+1e-140
    finite,arith=dual(nodes,loads,radii)
    tail=np.sqrt(tail2.sum(axis=(0,1)))*(1+1e-10)
    # For I_6 use the true local h/11 value leakage of the P6 complement.
    leak=np.max(np.diff(nodes))*np.sqrt(1+138**2)/11*(1+1e-12)
    full=np.hypot(finite,tail+leak*finite)*(1+1e-12)
    if not np.all(np.isfinite(full)) or np.any(tail<0) or np.any(radii<0):
        raise ArithmeticError('invalid directed prices')
    dst=root/'p6-low-adjoints.npz'
    np.savez_compressed(dst,nodes=nodes,p6=loads,radii=radii,tail2=tail2)
    print('P6_CONTINUOUS_ADJOINT',json.dumps(dict(finite=finite.tolist(),arithmetic=arith.tolist(),
          zero=tail.tolist(),leak=float(leak),whole=full.tolist(),sha=digest(dst))),flush=True)

if __name__=='__main__':
    price(Path(sys.argv[1]))
