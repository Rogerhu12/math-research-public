"""Change all Cartesian control rows of the saved biquintic torus at its true focal and fixed-metric contacts."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.ndimage import correlate1d
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.spatial import cKDTree
import reconstruct_and_change_the_actual_second_torus_in_one_exact_quintic_movie as parent
from exact_reconstructed_movie_before_local_riesz_corrections import ID,ZIP

SH=parent.SH
DEN=16*parent.DEN
OUT='corrected_dyadic_worlds_from_the_true_focal_and_metric_rows_of_the_second_torus.json'
PAR='attained_exact_dyadic_world_coefficients_after_coupled_contact_projection.npz'

def restore(p):
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    report=json.loads((p/parent.OUT).read_text())
    if (bound['run'],bound['sha256'])!=(ID,ZIP) or not report['finished']:
        raise ValueError('unexpected dyadic world checkpoint')
    saved=parent.ID;old_zip=parent.ZIP
    try:
        parent.ID,parent.ZIP=ID,ZIP
        W,_,_,_,_,cfg,marks=parent.recover(p)
    finally:parent.ID,parent.ZIP=saved,old_zip
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        if int(z['source'])!=saved or int(z['choice'])!=0 or int(z['denominator'])!=DEN or str(z['ref'])!=W.raw[4].sha:
            raise ValueError('different base controls or fixed material metric')
        K=z['controls'].copy();tk=z['times'].copy()
    with np.load(p/'other_true_bounded_quintic_world_direction.npz',allow_pickle=False) as z:
        j=int(z['choice']);a,h=report['choices'][j]
        if j!=report['best_changed'] or int(z['source'])!=saved or int(z['numerator'])!=h or int(z['gain_denominator'])!=16 or int(z['denominator'])!=parent.DEN:
            raise ValueError('the independently retained changed field does not match its reported gain')
        D=h*z['increment'].astype(np.int64)
    return W,cfg,marks,report,K,D,tk,j


def load_rows(B,position,multipliers):
    # Pack three independent world coordinates for each of six jet slots.
    at=np.asarray(position,dtype=int);out=[]
    for a in range(3):
        block=B.b[0][at].multiply(multipliers[:,0,a,None])
        for j in range(1,len(B.b)):
            block=block+B.b[j][at].multiply(multipliers[:,j,a,None])
        out.append(block)
    return hstack(out,format='csr')


def focal_state(F):
    T=F[:,1:3]
    gram=T@T.swapaxes(1,2);W=np.linalg.inv(np.linalg.cholesky(gram))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    b=(F[:,[3,4,4,5]]@n[:,:,None])[...,0].reshape(-1,2,2)
    ev,Q=np.linalg.eigh(W@b@W.swapaxes(1,2))
    return T,gram,n,ev,np.swapaxes(Q,1,2)@W


def top(values,n):
    k=min(int(n),len(values))
    return np.argpartition(values,-k)[-k:]


def cuts(F,B,V,C,wh,r,metric_level,audit=None):
    T,G,n,k,direction=focal_state(F);L=[];rhs=[];types=[]
    def append(B,ix,A,b,kind):
        L.append(load_rows(B,ix,A));rhs.extend(b.tolist());types.extend([kind]*len(ix))
    for j,sg in ((0,-1.),(1,1.)):
        value=sg*r*k[:,j];ix=top(value,16)
        v=direction[ix,j];vv=v[:,[0,0,1]]*v[:,[0,1,1]];vv[:,1]*=2.
        Hv=np.einsum('ni,nic->nc',vv,F[ix,3:]);tangent=np.einsum('ni,nic->nc',v,T[ix])
        a=np.linalg.solve(G[ix],(T[ix]@Hv[:,:,None]))[...,0]
        A=np.zeros((len(ix),6,3))
        A[:,1:3]=-sg*r*a[:,:,None]*n[ix,None,:]-2*value[ix,None,None]*v[:,:,None]*tangent[:,None,:]
        A[:,3:]=sg*r*vv[:,:,None]*n[ix,None,:]
        append(B,ix,A,.992-value[ix],'focal')
    Z=wh@V[:,1:3];ev,Q=np.linalg.eigh(Z@Z.swapaxes(1,2))
    for j,sg in ((0,-1.),(1,1.)):
        value=sg*(ev[:,j]-1.);ix=top(value,10);q=Q[ix,:,j]
        v=np.einsum('ni,nij->nj',q,wh[ix]);Tdir=np.einsum('ni,nic->nc',q,Z[ix])
        A=np.zeros((len(ix),3,3));A[:,1:3]=2*sg*v[:,:,None]*Tdir[:,None,:]
        append(C,ix,A,metric_level-value[ix],'spectrum')
    X=F[:,0];tree=cKDTree(X);ii=np.arange(len(X))
    for sg in (-1.,1.):
        near=tree.query(X+sg*r*n,k=2)[1];other=np.where(near[:,0]!=ii,near[:,0],near[:,1])
        d=X[other]-X;dd=(d*d).sum(axis=1)
        if dd.min()<=0:raise ValueError('different material sites share a world point')
        value=2*sg*r*np.einsum('ni,ni->n',d,n)/dd;ix=top(value,8);jj=other[ix]
        end=(2*sg*r*n[ix]-2*value[ix,None]*d[ix])/dd[ix,None]
        a=np.linalg.solve(G[ix],T[ix]@d[ix,:,None])[...,0]
        A=np.zeros((len(ix),6,3));A[:,0]=-end
        A[:,1:3]=(-2*sg*r/dd[ix,None,None])*a[:,:,None]*n[ix,None,:]
        E=np.zeros_like(A);E[:,0]=end
        L.append(load_rows(B,ix,A)+load_rows(B,jj,E))
        rhs.extend((.996-value[ix]).tolist());types.extend(['chord']*len(ix))
    matrix=vstack(L,format='csr')
    if audit is not None:
        # Re-evaluate the same fixed direction and ordered pair in the true perturbed world.
        control=audit;eps=2.e-5;U=B.jets(control);V1=C.jets(control)
        flat=control.transpose(2,0,1).reshape(-1)
        numerical=[]
        for col,sg in ((0,-1.),(1,1.)):
            value=sg*r*k[:,col];ix=top(value,16);v=direction[ix,col]
            def normal_value(Z):
                t=Z[ix,1:3];nn=np.cross(t[:,0],t[:,1]);nn/=np.linalg.norm(nn,axis=1)[:,None]
                hh=v[:,0,None]**2*Z[ix,3]+2*(v[:,0]*v[:,1])[:,None]*Z[ix,4]+v[:,1,None]**2*Z[ix,5]
                w=np.einsum('ni,nic->nc',v,t)
                return sg*r*np.sum(hh*nn,axis=1)/np.sum(w*w,axis=1)
            numerical.extend((normal_value(F+eps*U)-normal_value(F-eps*U))/(2*eps))
        for j,sg in ((0,-1.),(1,1.)):
            value=sg*(ev[:,j]-1.);ix=top(value,10);q=Q[ix,:,j]
            def strain(z):
                u=np.einsum('ni,nic->nc',q,wh[ix]@z[ix,1:3]);return sg*((u*u).sum(1)-1.)
            numerical.extend((strain(V+eps*V1)-strain(V-eps*V1))/(2*eps))
        for sg in (-1,1):
            near=tree.query(X+sg*r*n,k=2)[1];other=np.where(near[:,0]!=ii,near[:,0],near[:,1])
            d=X[other]-X;val=2*sg*r*(n*d).sum(1)/(d*d).sum(1);ix=top(val,8);jj=other[ix]
            def foot(z):
                nn=np.cross(z[ix,1],z[ix,2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
                chord=z[jj,0]-z[ix,0]
                return 2*sg*r*(nn*chord).sum(1)/(chord*chord).sum(1)
            numerical.extend((foot(F+eps*U)-foot(F-eps*U))/(2*eps))
        linear=matrix@flat;error=float(np.max(abs(linear-numerical)/np.maximum(1.,abs(linear))))
        if error>8.e-6:raise ArithmeticError(('full world focal/Gram/chord directional audit',error))
        print('actual local all-Cartesian control derivative audit',error,flush=True)
    return matrix,np.asarray(rhs),types


def field(rows,signature,cap):
    R=vstack([v[0] for v in rows],format='csr');b=np.concatenate([v[1] for v in rows])
    # Inverse metric on control rows: convolution with an autocorrelation in each periodic direction.
    # The explicit identity part leaves all three XYZ coefficients at every control site available.
    kernel=np.array([1.,4.,6.,4.,1.])/16 if signature==0 else np.array([1.,6.,15.,20.,15.,6.,1.])/64
    K=np.convolve(kernel,kernel);n=R.shape[0]
    Y=np.empty((n,R.shape[1]))
    for l in range(0,n,24):
        x=R[l:l+24].toarray().reshape(-1,3,*SH)
        y=correlate1d(correlate1d(x,K,axis=2,mode='wrap'),K,axis=3,mode='wrap')
        Y[l:l+24]=(.001*x+y).reshape(len(x),-1)
    H=R@Y.T;H=(H+H.T)/2;norm=np.sqrt(np.maximum(1e-22,H.diagonal()))
    H=H/norm[:,None]/norm[None,:]
    b=b/norm;H.flat[::n+1]+=.0002
    # Smooth dual of the minimum displacement satisfying the sampled linear inequalities.
    opt=minimize(lambda z:(.5*z@(H@z)+b@z,H@z+b),np.zeros(n),jac=True,bounds=[(0.,None)]*n,
                 method='L-BFGS-B',options=dict(maxiter=240,ftol=1.e-17,gtol=2.e-10))
    u=-(opt.x/norm)@Y
    largest=np.max(abs(u));u*=min(1.,cap/max(largest,1.e-30))
    f=u.reshape(3,*SH).transpose(1,2,0)
    return np.rint(DEN*f).astype(np.int32),dict(rows=n,iterations=int(opt.nit),original_peak=float(largest))


def at(t,kn):
    j=int(np.clip(np.searchsorted(kn,t,side='right')-1,0,len(kn)-2));w=(t-kn[j])/(kn[j+1]-kn[j])
    return j,w


def packet(K,t,kn,B,cache):
    j,w=at(t,kn);store=cache.setdefault(id(B),{})
    for h in list(store):
        if h not in (j,j+1):del store[h]
    for h in (j,j+1):
        if h not in store:store[h]=B.jets(K[h].astype(float)/DEN)
    return (1-w)*store[j]+w*store[j+1]


def choose_sites(W,cfg,report):
    fit=parent.old.parent.aff.mob.sw.fit
    eq=fit.unique_rows
    witness=np.array([z['q'] for z in report['rational_overloads'].values()])
    angle=2*np.pi*np.arange(8)/8
    ring=np.column_stack((np.cos(angle),np.sin(angle)))
    area=np.vstack([witness]+[(witness[:,None]+h*ring[None]).reshape(-1,2)%1 for h in (.0017,.0043,.0089)])
    raw=W.raw;extra=raw[9][:,1:3];op=parent.points
    working=eq(np.vstack((raw[2]['BG'].x[::2],extra,area,cfg[:,1:3],op((45,51),.387),op((33,35),.677))))
    met=eq(np.vstack((raw[6][::4],extra,op((39,45),.207))))
    full_geom=eq(np.vstack((raw[2]['BG'].x,extra,cfg[:,1:3],area,op((41,47),.628),op((37,43),.281),
                            op((59,65),.571),op((39,49),.841))))
    full_metric=eq(np.vstack((raw[6][::2],extra,op((43,49),.397),op((35,41),.781),op((57,63),.814))))
    return working,met,full_geom,full_metric


def finite_geometry(F,r):
    T,_,n,k,d=focal_state(F);i,j=np.unravel_index(abs(k).argmax(),k.shape)
    values=[r*abs(k[i,j])];witness=[('focal',int(i),d[i,j])]
    X=F[:,0];tree=cKDTree(X);ii=np.arange(len(X))
    for sg in (-1,1):
        near=tree.query(X+sg*r*n,k=2)[1];other=np.where(near[:,0]!=ii,near[:,0],near[:,1])
        v=X[other]-X;dd=(v*v).sum(axis=1)
        if dd.min()<=0:raise ValueError('coincident distinct sites')
        val=sg*2*r*(n*v).sum(axis=1)/dd;i=int(val.argmax())
        values.append(val[i]);witness.append(('chord',i,(int(other[i]),sg)))
    return np.array(values),witness


def exact_failure(K,t,tk,q,detail,endpoint):
    kind,i,data=detail;j,w=at(t,tk);f=Fraction
    alpha=(f(float(t))-f(float(tk[j])))/(f(float(tk[j+1]))-f(float(tk[j])))
    if kind=='focal':
        v=data/np.linalg.norm(data);direction=np.rint(2**28*v).astype(int).tolist();extra={}
    else:
        z,sign=data;direction=[];extra=dict(other=q[z],sign=sign)
    args=(K[j],K[j+1],alpha,q[i],direction)
    fees=[parent.cert.certify_overload(*args,f(*endpoint[key])/10,**extra) for key in ('D_rational','D_lower_rational')]
    return dict(kind=kind,time=float(t),knot=j,point=q[i].tolist(),direction=direction,
                other=None if 'other' not in extra else extra['other'].tolist(),sign=extra.get('sign'),working_cap=bool(fees[0]),diameter_lower=bool(fees[1]))


def working(K,tk,W,ref,qg,qm,rad,metric_level,suffix,out):
    bg=parent.geom.Basis(qg,*SH,2);bm=parent.geom.Basis(qm,*SH,1);wh=np.linalg.inv(np.linalg.cholesky(ref.at(qm)))
    shape=(2,*K.shape);V=np.lib.format.open_memmap('physical_repair_fields_'+str(suffix)+'.npy',mode='w+',dtype='<i4',shape=shape)
    V[:,0]=0;V[:,-1]=0
    cache={};history=[];left=None
    def rows(t):
        audit=None
        if float(t) in (float(tk[1]),float(tk[len(tk)//2])):
            sites=parent.points(SH);audit=.00081*np.column_stack((np.cos(2*np.pi*(sites[:,0]+sites[:,1])),np.sin(4*np.pi*sites[:,0]),np.cos(2*np.pi*sites[:,1]))).reshape(*SH,3)
        return cuts(packet(K,t,tk,bg,cache),bg,packet(K,t,tk,bm,cache),bm,wh,rad,metric_level,audit)
    for j in range(1,len(tk)-1):
        if left is None:left=rows((tk[j-1]+tk[j])*.5)
        mid=rows(tk[j]);right=rows((tk[j+1]+tk[j])*.5)
        stats=[]
        for method,trust in enumerate((.00036,.00093)):
            V[method,j],s=field((left,mid,right),method,trust);stats.append(s)
        left=right;history.append(stats)
        if not j%50:
            print('quintic coupled true focal and metric world controls',suffix,j,len(tk),stats,flush=True)
    V.flush()
    np.savez_compressed(out/('new_contact_and_metric_fields_on_explicit_parent_%d.npz'%suffix),
                        fields=V,knots=tk,denominator=DEN,parent=suffix,source=ID)
    return V,history


def actual_prices(K,tk,ref,bw,bg,times,geot,ep):
    A=np.linalg.inv(np.linalg.cholesky(ref.at(bw.x)))
    T0=bw.jets(K[0].astype(float)/DEN)[:,1:3];B=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    sides=np.zeros((2,2));att=[np.inf,np.inf];lb=[np.inf,np.inf];prev=[None,None];node=set(tk);cache={}
    for t in times:
        T=packet(K,t,tk,bw,cache)[:,1:3]
        for j,metric in enumerate((A,B)):
            z=metric@T;e=np.linalg.eigvalsh(z@z.swapaxes(1,2))
            sides[j]=np.maximum(sides[j],[1-e[:,0].min(),e[:,1].max()-1]);att[j]=min(att[j],e[:,0].min())
            if t in node:
                if prev[j] is not None:
                    edge,att[j],_=parent.whole_edge_lower(prev[j],z,att[j])
                    lb[j]=min(lb[j],edge)
                prev[j]=z
    sides[:,0]=np.maximum(sides[:,0],1-np.array(lb));g=np.zeros(3);where=None;cap=Fraction(*ep['D_rational'])
    r=np.nextafter(float(cap/10),np.inf);worst=-1.
    for t in geot:
        Y=packet(K,t,tk,bg,cache);v,hit=finite_geometry(Y,r);g=np.maximum(g,v)
        j=int(v.argmax())
        if v[j]>worst:
            worst=v[j];where=(t,hit[j])
    violation=None
    if worst>=1.:violation=exact_failure(K,where[0],tk,bg.x,where[1],ep)
    return dict(spectrum=sides.tolist(),geometry=g.tolist(),focal_or_chord_failure=violation,
                worst_time=float(where[0]),worst_point=bg.x[where[1][1]].tolist())


def main():
    ctx.prec=185;parent.cert.DEN=DEN
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,cfg,marks,prior,K0,other,tk,alt=restore(p);ref=W.raw[4]
    qg,qm,fg,fm=choose_sites(W,cfg,prior)
    bw=parent.geom.Basis(fm,*SH,1);bg=parent.geom.Basis(fg,*SH,2)
    exact_times=np.array([v['time'] for v in prior['rational_overloads'].values()])
    ts=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,W.raw[7][::4],(np.arange(91)+.73)/91,
                        (np.arange(89)+.519)/89,exact_times])
    tg=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,W.raw[8][::3],(np.arange(101)+.283)/101,
                        (np.arange(113)+.861)/113,exact_times])
    hist={};S=dict(finished=False,parent=ID,source_zip=ZIP,reference=ref.sha,shape=list(SH),knots=len(tk),
                   grids=dict(full_metric=[len(ts),len(fm)],full_geometry=[len(tg),len(fg)]),branches=hist)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    best=None;candidate=None;repair=None;minimum=float('inf')
    for ix in (0,alt):
        K=K0 if ix==0 else K0+other
        ep=prior['ends'][ix];cap=Fraction(*ep['D_rational']);r=np.nextafter(float(cap/10),np.inf)
        # End knots of each new correction vanish exactly, so these rational bounds belong to its own unchanged endpoints.
        if not ep['valid']:raise ValueError('source end constraints fail')
        base=actual_prices(K,tk,ref,bw,bg,ts,tg,ep)
        rec=dict(endpoint=ep,baseline=base,trials=[]);hist[str(ix)]=rec;save()
        V,work=working(K,tk,W,ref,qg,qm,r,min(.3425,max(base['spectrum'][0])-.0013),ix,o)
        rec['working_maximum_uncapped_displacements']=[max(z[i]['original_peak'] for z in work) for i in range(2)];save()
        for mode,numerator in ((0,4),(1,4),(0,2),(1,2),(1,6),(0,6)):
            d=np.rint((numerator/4.)*V[mode]).astype(np.int32)
            if np.any(d[[0,-1]]):raise ArithmeticError('changed protected end arrays')
            changed=K+d;value=actual_prices(changed,tk,ref,bw,bg,ts,tg,ep)
            peak=max(value['spectrum'][0]);geo=max(value['geometry']);value.update(mode=mode,numerator=numerator,denominator=4,nonzero=int(np.count_nonzero(d)))
            rec['trials'].append(value);save()
            key=[ix,mode,numerator]
            if value['nonzero'] and geo<minimum:
                minimum=geo;repair=key
                np.savez_compressed(o/'closest_full_contact_repair_with_its_own_stored_coordinates.npz',
                                     controls=changed,times=tk,denominator=DEN,choice=key,source=ID,ref=ref.sha)
            # Physical feasibility is evaluated before comparing complete held-tensor peaks.
            if value['nonzero'] and geo<1. and (best is None or peak<best):
                candidate=key;best=peak
                np.savez_compressed(o/PAR,controls=changed,times=tk,denominator=DEN,choice=key,source=ID,ref=ref.sha)
    S.update(finished=True,selected=candidate,closest_geometry=repair);save()
    print('physical corrections of the exactly witnessed biquintic torus',S['grids'],candidate,repair,
          [(k,z['baseline']['spectrum'],z['baseline']['geometry'],[(a['mode'],a['numerator'],a['spectrum'],a['geometry']) for a in z['trials']]) for k,z in hist.items()],flush=True)

if __name__=='__main__':main()
