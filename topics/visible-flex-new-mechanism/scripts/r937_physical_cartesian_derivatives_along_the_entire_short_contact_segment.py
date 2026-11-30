"""Signed source-ball inequalities along an actual short material segment and their physical six-jet derivatives."""
import numpy as np


def jets(f,t,p):
    return np.asarray(f.field(np.asarray(t),np.mod(p,2*np.pi)))


def sample_trace(parent,local,d,i,j,sign,angles=11):
    t0,p0=d.t[i],d.p[i];dt=d.t[j]-t0;dp=(d.p[j]-p0+np.pi)%(2*np.pi)-np.pi
    scale=(d.m[i]*dt)**2+d.D[i]**2*(dp+d.c[i]*dt)**2
    if not (0<scale<.25**2):return None
    # The directions are normalized only once, in the original target metric. All
    # trial rows on this interval use the same denominator and target radius.
    nodes=np.linspace(0.,1.,angles)
    roots=.5*(1-np.cos(np.pi*nodes))
    xi=np.unique(np.r_[roots,.5*(1+np.polynomial.legendre.leggauss(8)[0])])
    t=t0+xi*dt;p=p0+xi*dp;Y=jets(parent,t,p)
    Q=local.basis(t,np.mod(p,2*np.pi))
    if not np.isfinite(Y).all() or np.max(abs(Y[0]-d.Y[i])/(1+abs(d.Y[i])))>2e-7:
        raise ArithmeticError('actual source differs from dense true physical trace')
    original=Y[0].copy();U,V=original[1:3]
    N=np.cross(U,V);N=N/np.linalg.norm(N);G=original[1:3]@original[1:3].T
    vel=dt*Y[:,1]+dp*Y[:,2]
    acc=dt*dt*Y[:,3]+2*dt*dp*Y[:,4]+dp*dp*Y[:,5]
    rel=Y[:,0]-original[0]-sign*d.r*N
    cost=(np.einsum('ui,ui->u',vel,vel)+np.einsum('ui,ui->u',rel,acc))/scale
    bvel=dt*Q[:,1]+dp*Q[:,2]
    bacc=dt*dt*Q[:,3]+2*dt*dp*Q[:,4]+dp*dp*Q[:,5]
    # dN·acc = -(g^-1(T·acc))_r b_r (N·dq), with all source jets at the
    # source. The reflected and distinct-sheet endpoints use their own two-point
    # operator elsewhere; this chart formula is only for continuous same-side arcs.
    dual=np.linalg.solve(G,(acc@original[1:3].T).T).T
    correction=sign*d.r*(dual@Q[0,1:3])
    J=(2*bvel[:,:,None]*vel[:,None,:]+(Q[:,0]-Q[0,0])[:,:,None]*acc[:,None,:]+
       bacc[:,:,None]*rel[:,None,:]+correction[:,:,None]*N)/scale
    g,w=np.polynomial.legendre.leggauss(8);j=np.searchsorted(xi,.5*(1+g))
    chord=Y[-1,0]-original[0]
    endpoint=float((chord@chord-2*sign*d.r*(N@chord))/scale)
    quadrature=float(np.sum(w*(1-.5*(1+g))*cost[j]))
    return dict(xi=xi,t=t,p=p,Y=Y,Q=Q,source=original,scale=float(scale),dt=float(dt),dp=float(dp),
        normalized_endpoint=endpoint,gauss8_integral=quadrature,
        sign=sign,r=float(d.r),cost=cost,J=J.reshape(len(cost),-1))


def verify(tr,local_q_shape):
    tiny=np.longdouble
    base=tr['Y'].astype(tiny);base0=tr['source'].astype(tiny);s=tr['sign']*tr['r']
    dt=tiny(tr['dt']);dp=tiny(tr['dp']);checks=[]
    for seed in (49524,57011):
        direction=np.random.default_rng(seed).normal(size=local_q_shape);direction/=np.linalg.norm(direction)
        variation=(tr['Q']@direction).astype(tiny);target=tr['J']@direction.ravel()
        def read(h):
            D=base[:,0]-base0[0]+h*(variation[:,0]-variation[0,0])
            A=base+h*variation;Tan=base0[1:3]+h*variation[0,1:3]
            N=np.cross(Tan[0],Tan[1]);N=N/np.sqrt((N*N).sum())
            W=dt*A[:,1]+dp*A[:,2]
            K=dt*dt*A[:,3]+2*dt*dp*A[:,4]+dp*dp*A[:,5]
            return ((W*W).sum(axis=1)+((D-s*N)*K).sum(axis=1))/tr['scale']
        z=np.clongdouble('1e-20j');complex_result=read(z).imag/z.imag
        den=max(1.,np.linalg.norm(target));real=[]
        for h0 in ('1e-6','2.5e-7','6.25e-8','1.5625e-8'):
            h=tiny(h0)
            real.append([h0,float(np.linalg.norm((read(h)-read(-h))/(2*h)-target)/den)])
        comp=float(np.linalg.norm(complex_result-target)/den);ok=comp<4e-4 and min(v for _,v in real[-2:])<4e-4
        checks.append(dict(seed=seed,complex_error=comp,central=real,passes=ok))
    return checks


def collect(parent,local,d,pairs):
    seen=set();traces=[];meta=[];allrows=[];allJ=[]
    for i,j,side,sg,score in pairs:
        if side!=1 or (i,j,sg) in seen:continue
        seen.add((i,j,sg))
        tr=sample_trace(parent,local,d,i,j,sg)
        if tr is None:continue
        tests=verify(tr,local.q.shape)
        if not all(v['passes'] for v in tests):raise ArithmeticError('whole two-jet trace derivative fails '+str(tests))
        # Only the actually measured inward quadratic defects produce the extra
        # spatial constraints. Positivity on the finite tables alone proves no sphere.
        inds=np.argsort(tr['cost'])[:4]
        if tr['cost'][inds[0]]<0:
            allrows.extend(-tr['cost'][inds]);allJ.extend(-tr['J'][inds])
        meta.append(dict(source=i,target=j,sign=sg,peak_parameter=float(tr['xi'][inds[0]]),
            source_label=[d.t[i],d.p[i]],target_label=[d.t[j],d.p[j]],least_margin=float(tr['cost'][inds[0]]),
            peak_label=[float(tr['t'][inds[0]]),float(tr['p'][inds[0]])],sampled_gauss8=tr['gauss8_integral'],
            direct_endpoint_value=tr['normalized_endpoint'],checks=tests))
        if len(meta)>=12:break
    if allrows:traces=[('signed_trace_second_variation',np.asarray(allrows),np.asarray(allJ))]
    return traces,meta


def support(meta,d):
    out=[]
    for row in meta:
        if row['least_margin']>=0:continue
        i=row['source'];t,p=row['peak_label']
        t0,p0=row['source_label'];t1,p1=row['target_label']
        from r937_terminal_strip_as_six_physical_boundary_values import LEFT,HIGH
        clearance=min(t-LEFT,HIGH-t)
        if clearance<=0:continue
        for k in (1.,2.5):
            h=min(.91*clearance,max(k*abs(t1-t0),.003/d.m[i]))
            width=min(.52,max(2*abs((p1-p0+np.pi)%(2*np.pi)-np.pi),.055/d.D[i]))
            if h>1e-7 and not any(abs(t-x)<.3*h and abs((p-y+np.pi)%(2*np.pi)-np.pi)<.3*width
                                  and .51<h/z<1.9 for x,y,z,w in out):
                out.append((t,p,h,width))
        if len(out)>=12:break
    return out
