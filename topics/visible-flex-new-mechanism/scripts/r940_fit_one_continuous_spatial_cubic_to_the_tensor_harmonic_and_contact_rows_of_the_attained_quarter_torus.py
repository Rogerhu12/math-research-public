"""Fit coupled Cartesian field increments at the actual physical time knots of trial 19."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix, kron
import attained_time_coupled_quarter_torus as graph

fit = graph.fit
OUT = 'joint_complete_spatial_response_on_the_retained_quarter_cubic.json'
PAR = 'actual_complete_spatial_response_quarter_fields_integer.npz'
WINNER = 'retained_coupled_physical_quarter_control_array.npz'
CERTIFIED_GRAPH = 48916230131
GRAPH_ZIP = '21631a2ecad81e9e39cd1a62828ace8b05fdb46ecc99f97e2b4727e8baf67130'


def restore(p):
    m,nodes,bank,current,rec=graph.load_world(p)
    report=json.loads((p/graph.OUT).read_text())
    if not report['finished'] or report['source']!=graph.ID or report['old_selection']!=current:
        raise ArithmeticError('incomplete or different time-coupled graph')
    with np.load(p/graph.PAR,allow_pickle=False) as z:
        if int(z['denominator'])!=graph.DEN or int(z['source'])!=graph.ID or not np.array_equal(z['knots'],nodes):
            raise ArithmeticError('different world field grid')
        k=report['selection'] if report['selection'] is not None else 0
        C=z['controls'][k]
        if k==0 and not np.array_equal(C,bank[current]):
            raise ArithmeticError('retained graph world does not match trial 19')
    return m,nodes,C,report['endpoints'][k]


class CoarseSpace:
    """Dyadic interpolation of a free 5^3 lattice into the parent's actual 9^3 field."""
    def __init__(self):
        x=np.arange(9)[:,None]/2
        a=csr_matrix(np.maximum(0,1-abs(x-np.arange(5)[None,:])))
        self.P=kron(a,kron(a,a),format='csr')
        self.n=3*self.P.shape[1]

    def trace(self,raw):
        op=fit.volume.Trace(raw)
        return op, [(row@self.P).tocsr() for row in op.rows]

    def field(self,coarse):
        return np.stack([(self.P@k.reshape(-1,3)).reshape(9,9,9,3) for k in coarse])


def adjoint(R,forces):
    # Input forces are derivatives with respect to the raw six or three world jets.
    return sum((a.T@f for a,f in zip(R,forces)),start=np.zeros((R[0].shape[1],3))).ravel()


def station(R,i,forces):
    value=np.zeros((R[0].shape[1],3))
    for a,f in zip(R,forces):
        start,end=a.indptr[i:i+2]
        value[a.indices[start:end]]+=a.data[start:end,None]*f
    return value.ravel()


def areas(m,F,op,R,c,need_h):
    W=op.add(F,c)
    T=W[:,1:3];g=T@T.swapaxes(1,2);jac=np.sqrt(np.linalg.det(g))
    area=jac.mean()
    if not np.isfinite(area) or min(jac)<=0:raise ArithmeticError('singular area section')
    tau=jac[:,None,None]*(np.linalg.inv(g)@T)/(area*len(T))
    ar=adjoint(R[1:3],tau.swapaxes(0,1))
    if not need_h:return m.d.scale(T),ar,[],[]
    sh=(31,37);H=fit.rows.PeriodicForms(T.reshape(*sh,2,3))
    val,stress=H.rows((1.,0.))
    hr=[]
    for Z in stress[1:]:
        d=2*Z.reshape(-1,2,2)@T/len(T)
        hr.append(adjoint(R[1:3],d.swapaxes(0,1)))
    return m.d.scale(T),ar,val[1:],hr


def spectral(F,J,c,space,scale):
    op,R=space.trace(F)
    Q=scale*(J@op.add(F,c)[:,1:3]);G=Q@Q.swapaxes(1,2)
    eig,ax=np.linalg.eigh(G);result=[]
    for side,k in ((-1,0),(1,1)):
        err=side*(eig[:,k]-1)
        ix=np.argsort(err)[-18:]
        for i in ix:
            v=ax[i,:,k];z=v@Q[i];a=v@J[i]
            direct=station(R[1:3],i,2*side*scale*a[:,None]*z[None,:])
            result.append((direct,-side*eig[i,k],float(err[i]),int(i),side,v))
    return result


def contact(raw,c,space,scale,r):
    op,R=space.trace(raw);Z=op.add(raw,c)
    X=Z[:,0];T=Z[:,1:3];H=Z[:,[3,4,4,5]].reshape(-1,2,2,3)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    B=(H@n[:,None,:,None])[...,0];k=np.linalg.eigvalsh(W@B@W.swapaxes(1,2))
    rr=r/scale;tree=cKDTree(X);ii=np.arange(len(X));result=[]
    for sign,ind in ((-1,0),(1,1)):
        for i in np.argsort(sign*k[:,ind])[-4:]:
            t,h,e=fit.rows.contact_coefficients(X[i],T[i],H[i],rr,sign)
            f=[np.zeros(3),t[0],t[1],h[0,0],h[0,1]+h[1,0],h[1,1]]
            result.append((station(R,i,f),.5*rr*e,float(rr*e)))
        neighbor=tree.query(X+sign*rr*n,k=2)[1]
        jj=np.where(neighbor[:,0]==ii,neighbor[:,1],neighbor[:,0])
        delta=X[jj]-X;d2=np.sum(delta**2,axis=1)
        if np.min(d2)<=0:raise ArithmeticError('coincident material sites')
        v=2*sign*rr*np.sum(delta*n,axis=1)/d2
        for i in np.argsort(v)[-4:]:
            j=jj[i];e,u,w,t=fit.rows.ordered_foot_coefficients(X[i],X[j],T[i],rr,sign)
            z=station(R[:3],i,[u,t[0],t[1]])+station(R[:1],j,[w])
            result.append((z,.5*e,float(e)))
    return result


class Rows:
    def __init__(self,n):
        self.n=n;self.rows=[];self.cols=[];self.coeffs=[];self.rhs=[]

    def append(self,parts,b):
        i=len(self.rhs);self.rhs.append(float(b))
        for start,x in parts:
            v=np.atleast_1d(x);j=np.flatnonzero(v)
            if len(j):
                self.rows.append(np.full(len(j),i,np.int32));self.cols.append((start+j).astype(np.int32));self.coeffs.append(v[j])

    def matrix(self):
        return csr_matrix((np.concatenate(self.coeffs),(np.concatenate(self.rows),np.concatenate(self.cols))),
                          shape=(len(self.rhs),self.n))


def build(m,nodes,control,start_radius,space):
    ts=m.W.M.ts
    times=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,ts[::6],(np.arange(59)+.371)/59,ts[315],1.])
    htimes=set(np.r_[nodes,ts[315],1.])
    count=len(times);n=space.n;nfield=len(nodes)*n
    epos=nfield+count;hpos=epos+1
    U,E=Rows(hpos+1),Rows(hpos+1)
    ref=None;ref_grad=None;fd=None;ids=np.arange(len(m.W.q))[::2]
    geometry=fit.model.reg.Basis(fit.model.fit.points((29,37)),*fit.model.reg.SH,2)
    for it,t in enumerate(times):
        j=np.clip(nodes.searchsorted(t,side='right')-1,0,len(nodes)-2)
        a=float((t-nodes[j])/(nodes[j+1]-nodes[j]))
        def block(x):return [(j*n,(1-a)*x),((j+1)*n,a*x)]
        c=((1-a)*control[j]+a*control[j+1])/graph.DEN
        state=m.state(t);A=m.base(state,(31,37))[:,:3];AO,AR=space.trace(A)
        sc,area,harm,hrows=areas(m,A,AO,AR,c,t in htimes)
        scale_var=nfield+it
        E.append([*block(-area),(scale_var,[1.])],0)
        F,J=m.registered(t,state,ids);F=F[:,:3]
        ss=spectral(F,J,c,space,sc)
        for x,z,val,qi,sg,v in ss:U.append([*block(x),(scale_var,[z]),(epos,[-1.])],-val)
        shape=m.deform(m.d.raw(state[0],geometry),state[1])
        for x,z,val in contact(shape,c,space,sc,start_radius):
            U.append([*block(x),(scale_var,[z])],max(.9991,val)-val)
        if t in htimes:
            if ref is None:ref=np.asarray(harm);ref_grad=hrows
            for k,(y,hy) in enumerate(zip(harm,hrows)):
                for sg in (-1.,1.):
                    U.append([*block(sg*hy),(0,-sg*ref_grad[k]),(hpos,[-1.])],-sg*(y-ref[k]))
        if it==count//2:
            direction=np.sin(np.arange(n)*.183).reshape(1,-1);d=space.field(direction)[0]
            h=2**-15;x,z,base,qi,sign,v=ss[-1]
            def price(gain):
                r=c+gain*d
                scale=m.d.scale(AO.add(A,r)[:,1:3])
                q=scale*(J[qi]@fit.volume.Trace(F[qi:qi+1]).add(F[qi:qi+1],r)[0,1:3])
                return sign*((v@q)@(v@q)-1)
            fd=float(abs((price(h)-price(-h))/(2*h)-(x+z*area)@direction[0]))
            if fd>1e-7:raise ArithmeticError(('area plus frozen tangent response',fd))
    return U,E,fd,count


def solve(rows,eq,space,nodes,count):
    a=rows.matrix();b=np.array(rows.rhs);e=eq.matrix();f=np.array(eq.rhs)
    nw=len(nodes)*space.n;cost=np.zeros(a.shape[1]);cost[-2]=1
    directions=[];checks=[]
    for trust,release,weight in ((.004,False,.02),(.012,False,.09),(.004,True,.03),(.012,True,.12)):
        cost[-1]=weight
        bounds=[(-trust,trust)]*nw+[(None,None)]*count+[(0,None),(0,None)]
        for l in range(space.n):
            # Both endpoint deformations are available in the released branch;
            # the physical landmark and diameter certificate is restored later.
            if not release:
                bounds[l]=(0,0);bounds[nw-space.n+l]=(0,0)
        q=linprog(cost,A_ub=a,b_ub=b,A_eq=e,b_eq=f,bounds=bounds,method='highs',
                  options={'time_limit':125.})
        checks.append(dict(trust=trust,release=release,weight=weight,success=bool(q.success),status=int(q.status)))
        if q.success:
            checks[-1].update(metric=float(q.x[-2]),period=float(q.x[-1]))
            d=space.field(q.x[:nw].reshape(len(nodes),-1))
            if np.max(abs(d))>1e-11:directions.append((d,len(checks)-1))
    return directions,checks


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    m,nodes,C,ep=restore(p);R=np.nextafter(float((arb(ep['D'])/10).upper()),np.inf)
    space=CoarseSpace();U,E,fd,count=build(m,nodes,C,R,space)
    directions,checks=solve(U,E,space,nodes,count)
    del U,E
    trials=[C];keys=[[-1,0]]
    for d,program in directions:
        for gain in (16,8,4,2,1):
            a=C+np.rint(graph.DEN*gain*d/16).astype(np.int64)
            if all(fit.bounds.slope(v)<graph.DEN for v in a) and not any(np.array_equal(a,b) for b in trials):
                trials.append(a);keys.append([program,gain])
    marks=[fit.bounds.enclose(m.d,m.bank,m.C,k) for k in trials]
    good=[k for k,v in enumerate(marks) if v.get('valid')]
    if 0 not in good:raise ArithmeticError('the incoming physical movement was lost')
    np.savez_compressed(o/PAR,knots=nodes,controls=np.array(trials),keys=np.array(keys),denominator=graph.DEN,
                        source=CERTIFIED_GRAPH,prior=C)
    D=dict(source=CERTIFIED_GRAPH,source_zip=GRAPH_ZIP,fd=fd,working_times=count,field_dimension=len(nodes)*space.n,
           checks=checks,keys=keys,marks=marks,trials=[],selected=None,finished=False)
    save=lambda:(o/OUT).write_text(json.dumps(D));save()
    ts=m.W.M.ts;ids=np.arange(len(m.W.q));W=m.W
    spec=set(np.unique(np.r_[nodes,ts,(ts[:-1]+ts[1:])/2,W.view['price_times'],(np.arange(197)+.429)/197]))
    geo=set(np.unique(np.r_[nodes,ts,W.view['geometry_times'],(np.arange(193)+.771)/193]))
    laws=set(np.unique(np.r_[nodes,ts[::4],ts[315],1.,(np.arange(47)+.619)/47]))
    schedule=sorted(spec|geo|laws)
    peaks=np.zeros((len(trials),2));ratios=np.zeros((len(trials),3));law={k:[] for k in good}
    active=set(good);radii={k:np.nextafter(float((arb(marks[k]['D'])/10).upper()),np.inf) for k in good}
    D['price_grids']=[len(spec),len(ids),len(geo),len(laws)];D['rejected']={}
    for it,t in enumerate(schedule):
        st=m.state(t);area=m.base(st,(61,67))[:,:3];at=fit.volume.Trace(area)
        if t in spec:
            F,J=m.registered(t,st,ids);F=F[:,:3];tf=fit.volume.Trace(F)
        if t in geo:
            G=m.deform(m.d.raw(st[0],W.gf),st[1]);tg=fit.volume.Trace(G)
        if t in laws:
            H=m.base(st,(43,49))[:,:3];th=fit.volume.Trace(H)
        cache={}
        for k in sorted(active):
            c=fit.model.op.interpolate(t,nodes,trials[k])/graph.DEN
            key=c.tobytes()
            if key not in cache:
                sc=m.d.scale(at.add(area,c)[:,1:3])
                s=fit.model.core.spectrum(sc*(J@tf.add(F,c)[:,1:3])) if t in spec else None
                shape=sc*tg.add(G,c) if t in geo else None
                h=fit.model.core.laws(th.add(H,c),sc,(43,49))[:3] if t in laws else None
                cache[key]=(s,shape,h,{})
            s,shape,h,prices=cache[key]
            if s is not None:peaks[k]=np.maximum(peaks[k],s)
            if h is not None:law[k].append(h)
            if shape is not None:
                if radii[k] not in prices:prices[radii[k]]=fit.model.prev.aff.contact_price(shape,radii[k])
                ratios[k]=np.maximum(ratios[k],prices[radii[k]])
                if k and max(ratios[k])>=1:
                    active.remove(k);D['rejected'][k]=dict(time=float(t),geometry=ratios[k].tolist())
        if (it+1)%60==0:
            D.update(audited=it+1,spectrum=peaks.tolist(),geometry=ratios.tolist(),surviving=sorted(active));save()
    def summarize(z):
        a=np.array(z);times=sorted(laws)
        return dict(ranges=np.ptp(a,axis=0).tolist(),early=(a[times.index(ts[315])]-a[0]).tolist(),terminal=(a[-1]-a[0]).tolist())
    measures={k:summarize(law[k]) for k in active}
    valid=sorted((k for k in active if k and max(peaks[k])<max(peaks[0])-1e-10),key=lambda k:max(peaks[k]))
    repairs=sorted((k for k in active if k and max(ratios[0])>=1),key=lambda k:max(peaks[k]))
    joint=next((k for k in valid if abs(measures[k]['terminal'][2])<abs(measures[0]['terminal'][2]) and
                max(map(abs,measures[k]['early'][:2]))<max(map(abs,measures[0]['early'][:2]))),None)
    best=joint if joint is not None else valid[0] if valid else repairs[0] if repairs else None
    D['repaired_failed_baseline']=bool(best is not None and best not in valid)
    if best is not None:
        np.savez_compressed(o/WINNER,knots=nodes,controls=trials[best],denominator=graph.DEN,selection=best,source=CERTIFIED_GRAPH)
    D.update(selected=best,intrinsic_and_metric=joint,finished=True,audited=len(schedule),spectrum=peaks.tolist(),
             geometry=ratios.tolist(),measures=measures,surviving=sorted(active));save()
    print('global physical cubic and common-time shape stress on the attained quarter',D['price_grids'],D['field_dimension'],
          peaks[0],ratios[0],measures[0],best,None if best is None else (peaks[best],ratios[best],marks[best],measures[best]),flush=True)


if __name__=='__main__':main()
