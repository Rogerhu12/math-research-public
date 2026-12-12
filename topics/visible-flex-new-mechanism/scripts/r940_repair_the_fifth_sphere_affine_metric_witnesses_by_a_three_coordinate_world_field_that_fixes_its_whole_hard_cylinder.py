"""Change the physical cap above the hard cylinder while retaining its marked terminal chords."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse import csr_matrix, vstack, eye

import r940_continue_the_actual_axial_fifth_sphere_with_all_affine_metric_components_compatible_with_its_two_required_waist_chords as affine

mid=affine.mid
sec=affine.secants


def cubic(u,order):
    a=np.abs(u)
    if order==0:
        return np.where(a<1,(4-6*a*a+3*a**3)/6,np.maximum(2-a,0)**3/6)
    if order==1:
        return np.sign(u)*np.where(a<1,(-12*a+9*a*a)/6,-.5*np.maximum(2-a,0)**2)
    return np.where(a<1,-2+3*a,np.maximum(2-a,0))


def basis(x,H,box,order):
    # Translate z by the *actual* upper rim height. The first vertical knot
    # starts at zero with zero value, first and second derivatives.
    ox,oy,dx,dy,dz=box
    a=np.asarray(order)
    s=np.where(x[:,2]<0.,-1.,1.)
    coordinates=[(x[:,0]-ox)/dx,(x[:,1]-oy)/dy,(abs(x[:,2])-H)/dz]
    knots=(np.arange(6),np.arange(6),np.arange(4)+2)
    v=[cubic(u[:,None]-k[None,:],int(d))/width**d for u,k,d,width in zip(coordinates,knots,a,(dx,dy,dz))]
    b=np.einsum('pi,pj,pk->pijk',*v).reshape(len(x),-1)*s[:,None]**a[2]
    # Component z is odd under reflection; the coeffs never act around z=0.
    return b,s


def world(t,q,original,coeff,box,H):
    z=original(t,q)
    if not np.any(coeff):return z
    x=z[:,0];out=z.copy()
    def field(a):
        b,s=basis(x,H,box,a);d=b@coeff;d[:,2]*=s
        return d
    out[:,0]+=field([0,0,0])
    unit=np.eye(3,dtype=int)
    DV=np.stack([field(e) for e in unit],axis=1)
    out[:,1:]+=z[:,1:]@DV
    pairs=[(1,1),(1,2),(2,2)]
    for i in range(3):
        for j in range(i+1):
            v=field(unit[i]+unit[j])
            for k,(m,n) in enumerate(pairs):
                a=z[:,m,i]*z[:,n,j]
                if i!=j:a+=z[:,m,j]*z[:,n,i]
                out[:,3+k]+=a[:,None]*v
    return out


def check_six_jets(box,H):
    rng=np.random.default_rng(19581)
    coeff=.02*rng.normal(size=(144,3));dx,dy,dz=box[2:]
    def polynomial(t,q):
        p=q[:,0];u=q[:,1]
        x=np.stack((box[0]+2.37*dx+.3*p+.15*u+.17*p*u,
                    box[1]+2.12*dy-.2*p+.41*u+.09*u*u,
                    t*(H+2.63*dz+.17*p+.08*u+.07*p*p)),axis=1)
        a=np.stack((.3+.17*u,-.2+0*p,t*(.17+.14*p)),axis=1)
        b=np.stack((.15+.17*p,.41+.18*u,0*p+t*.08),axis=1)
        return np.stack((x,a,b,np.tile([0.,0.,t*.14],(len(q),1)),
                         np.tile([.17,0.,0.],(len(q),1)),np.tile([0.,.18,0.],(len(q),1))),axis=1)
    q=np.array([[.022,.012],[-.034,.055]]);h=1e-5;worst=0.
    for sign in (-1.,1.):
        z=world(sign,q,polynomial,coeff,box,H)
        for a in range(2):
            d=np.eye(2)[a]*h
            plus=world(sign,q+d,polynomial,coeff,box,H)
            minus=world(sign,q-d,polynomial,coeff,box,H)
            ix=[1,3,4] if a==0 else [2,4,5]
            worst=max(worst,float(np.max(np.abs((plus[:,:3]-minus[:,:3])/(2*h)-z[:,ix]))))
    if worst>2e-7:raise ArithmeticError(('nonlinear physical six-jet gate',worst))
    return worst


def derivatives(z,ref,r,H,box,foot,remote):
    x=z[:,0];T=z[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    own=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    refT=ref[:,1:3];W=np.linalg.inv(np.linalg.cholesky(refT@refT.swapaxes(1,2)))
    U=W@T
    unit=np.eye(3,dtype=int);b,s=basis(x,H,box,[0,0,0])
    grad=np.stack([basis(x,H,box,e)[0] for e in unit],axis=2)
    parity=np.stack((np.ones(len(x)),np.ones(len(x)),s),axis=1)
    def product(l,v):
        return (l[:,:,None]*(v*parity)[:,None,:]).reshape(len(x),-1)
    G=U@U.swapaxes(1,2);delta=G-np.eye(2);rows=[];values=[];weights=[]
    def add(a,v,w):
        rows.append(csr_matrix(a));values.append(np.asarray(v));weights.append(np.broadcast_to(w,len(v)))
    peak=np.linalg.norm(delta,axis=(1,2))
    for i,j in ((0,0),(0,1),(1,1)):
        row=product(np.einsum('pfi,pi->pf',grad,U[:,i]),U[:,j])+product(np.einsum('pfi,pi->pf',grad,U[:,j]),U[:,i])
        add(row,-delta[:,i,j],(1 if i==j else np.sqrt(2))*(.12+(peak/max(peak.max(),1e-9))**3))
    II=np.einsum('pij,pj->pi',z[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    k,V=np.linalg.eigh(own@II@own.swapaxes(1,2))
    v=V.swapaxes(1,2)@own@T
    gn=np.einsum('pfi,pi->pf',grad,n)
    for j in range(2):
        w=v[:,j];g=np.einsum('pfi,pi->pf',grad,w);hh=np.zeros_like(g)
        for l in range(3):
            for m in range(l+1):
                h=basis(x,H,box,unit[l]+unit[m])[0]
                hh+=((1 if l==m else 2)*w[:,l]*w[:,m])[:,None]*h
        load=r*(product(hh+k[:,j,None]*gn,n)-2*k[:,j,None]*product(g,w))
        curve=r*k[:,j];idx=abs(curve)>.72
        add(load[idx],np.clip(curve[idx],-.945,.945)-curve[idx],.10+9*np.maximum(0.,abs(curve[idx])-.78))
    i,j=foot,remote
    if len(i):
        y=x[j%len(x)].copy();y[j>=len(x),2]*=-1
        d=y-x[i];length=np.linalg.norm(d,axis=1);keep=length>2e-4
        y=y[keep];i=i[keep];d=d[keep];length=length[keep]
        by,sign=basis(y,H,box,[0,0,0])
        py=np.stack((np.ones(len(i)),np.ones(len(i)),sign),axis=1)
        dd=by[:,:,None]*py[:,None,:]-b[i,:,None]*parity[i,None,:]
        gd=np.einsum('pfi,pi->pf',grad[i],d)
        rem=dd-gd[:,:,None]*parity[i,None,:]
        val=2*r*np.sum(n[i]*d,axis=1)/length**2
        row=2*r*rem*n[i,None,:]/length[:,None,None]**2
        row+=val[:,None,None]*(gn[i,:,None]*(n[i]*parity[i])[:,None,:]-2*dd*d[:,None,:]/length[:,None,None]**2)
        add(row.reshape(len(i),b.shape[1]*3),np.clip(val,-.94,.94)-val,.13+9*np.maximum(0,abs(val)-.8))
    weights=np.concatenate(weights);A=vstack(rows).tocsr();y=np.concatenate(values)
    return A.multiply(weights[:,None]).tocsr(),y*weights


def fit(z,ref,r,H,box,aux):
    feet=np.flatnonzero(aux['dscore']>.73);remote=aux['endpoint'][feet]
    A,y=derivatives(z,ref,r,H,box,feet,remote);dim=A.shape[1]
    A=vstack((A,.14*eye(dim,format='csr')));target=np.r_[y,np.zeros(dim)]
    # The derivative of a uniform cardinal cubic is the quadratic partition
    # times adjacent coefficient differences. Include zero exterior coefficients.
    dx,dy,dz=box[2:]
    lim=.76/(2*np.sqrt(3*(dx**-2+dy**-2+dz**-2)))
    sol=lsq_linear(A,target,bounds=(-lim,lim),lsq_solver='lsmr',tol=5e-6,max_iter=55,lsmr_maxiter=85)
    if not np.all(np.isfinite(sol.x)):raise ArithmeticError('nonfinite physical controls')
    return sol.x.reshape(-1,3),dict(cost=float(sol.cost),optimality=float(sol.optimality),cap=float(lim),status=int(sol.status))


def save(path,obj):
    tmp=path.with_suffix('.partial')
    tmp.write_text(json.dumps(obj,separators=(',',':')));tmp.replace(path)


def run(world0,first,middle,axis,affine_report,grid,cylinder,contact,r,folder,times,score,parent_cap="1.06-slack"):
    base,_,_=affine.restore(world0,first,middle,axis,score);obj=json.loads(Path(affine_report).read_text())
    keys=('gram','focal','ordinary','cylinder','all_angle_deficit','hard_focal')
    # Fix the actual full-affine state with the lower registered spectrum
    # and the two endpoint witnesses evaluated using their available slack.
    parent=next(x for x in obj['independent'] if x['focal_cap']==parent_cap
                and x['rows'] and x['rows'][0]['t']==0. and x['rows'][-1]['t']==1.)
    knots=np.array(parent['knots']);co=np.array(parent['symmetric_metric'])
    def orig(t,q):return base(t,q)@np.linalg.cholesky(affine.matrix(affine.interpolate(t,knots,co)))
    hot=[max(parent['rows'],key=lambda q:q[k]) for k in keys]
    labels=[]
    for v in hot:
        p=v['material_feet'];labels.extend([*p[:4],p[5],*p[6]])
    proof=obj['all_affine_terminal_floor']
    # Some sections store the direction count and their witness records under
    # separate keys. Collect the explicitly reported material pairs at any depth.
    def witness_sites(node):
        if isinstance(node,dict):
            material=node.get('material')
            if isinstance(material,list) and len(material)==2 and all(np.isscalar(x) for x in material):
                yield material
            for value in node.values():
                if isinstance(value,(dict,list)):yield from witness_sites(value)
        elif isinstance(node,list):
            for value in node:
                if isinstance(value,(dict,list)):yield from witness_sites(value)
    labels.extend(witness_sites(proof))
    q=sec.canonical(grid(16,33,.357,labels));initial=orig(0.,q)
    times=np.unique(np.r_[times,knots,[v['t'] for v in hot]])
    # A fixed world box is part of the new field at every time, independent of refinements.
    sample=np.concatenate([orig(float(t),q)[:,0] for t in (0.,.5,1.)]);lo=sample.min(0);hi=sample.max(0)
    box=[lo[0],lo[1],max(.1,(hi[0]-lo[0])/5),max(.1,(hi[1]-lo[1])/5),max(.09,(hi[2]-lo[2])/5)]
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True);dest=folder/'nonlinear-fifth-world-beyond-both-affine-and-conformal-endpoint-windows.json'
    obj=dict(parent=parent['focal_cap'],protected_cylinder=True,box=box,knots=times.tolist(),controls=[],fits=[],independent=[])
    origin=np.zeros((1,2));c=[]
    obj['six_jet_gate']=check_six_jets(box,float(orig(0.,origin)[0,0,2]))
    print('TWO-SIDED NONLINEAR PHYSICAL JET AUDIT',obj['six_jet_gate'],flush=True)
    for t in times:
        z=orig(t,q);H=float(orig(t,origin)[0,0,2]);_,aux=sec.contact(z,initial,r,cylinder(t,q),q,t,orig,contact)
        if t==0.:v=np.zeros((144,3));stat={}
        else:v,stat=fit(z,initial,r,H,box,aux)
        c.append(v);obj['controls'].append(v.tolist());obj['fits'].append(stat);save(dest,obj)
    c=np.array(c);q=sec.canonical(grid(25,51,.693,labels));initial=orig(0.,q)
    rim=np.c_[np.zeros(513),np.arange(513)/513]
    tf=np.unique(np.r_[times,.41*times[:-1]+.59*times[1:],.72*times[:-1]+.28*times[1:]])
    for gain in (0.,.25,.5,.75,1.):obj['independent'].append(dict(gain=gain,rows=[]))
    for t in tf:
        j=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
        f=(t-times[j])/(times[j+1]-times[j]);coeff=(1-f)*c[j]+f*c[j+1]
        hard=mid.perimeter(orig(t,rim));H=hard[2];cache={}
        def old(s,p):
            if s!=t:raise ValueError('wrong physical time')
            key=(p.shape,np.ascontiguousarray(p).tobytes())
            if key not in cache:cache[key]=orig(s,p)
            return cache[key]
        zero=lambda zz:(0.,{'material':[0.,0.]})
        for item in obj['independent']:
            def actual(s,p):return world(s,p,old,item['gain']*coeff,box,H)
            z=actual(t,q);pk,a=sec.contact(z,initial,r,zero,q,t,actual,contact)
            cyl,i=mid.cylinder_ratio(z[:,0],a['N'],hard,r);gap,h,k=mid.cylinder_test(z,a['N'],hard,r)
            j0=int(np.argmax(a['dscore']));ix=int(a['endpoint'][j0]);n=len(q)
            row=dict(t=float(t),gram=float(pk[0]),focal=float(pk[1]),ordinary=float(pk[2]),cylinder=cyl,
                     all_angle_deficit=gap,hard_focal=k,material_feet=[q[np.argmax(a['gram_error'])].tolist(),
                     q[np.argmax(a['focal'])].tolist(),q[j0].tolist(),q[ix%n].tolist(),bool(ix>=n),q[i].tolist(),[q[u].tolist() for u in h]])
            item['rows'].append(row)
        save(dest,obj)
    for item in obj['independent']:
        print('THREE PHYSICAL FIFTH-SPHERE COORDINATES BEYOND THE AFFINE WITNESSES',item['gain'],
              {k:max(v[k] for v in item['rows']) for k in keys},flush=True)
    return obj
