"""Move shared physical arc endpoints on the attained curved torus, including a true initial similarity."""
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation

import curved_registered_physical_torus_sections as parent
from selected_attained_curved_physical_movie import ID, ZIP

gram=parent.gram
phys=parent.physical
fit=parent.sections.fit
OUT='joined_material_disk_fields_at_the_shared_vertices_of_the_actual_curved_torus.json'
PAR='the_integrable_shared_vertex_fields_and_the_actual_initial_similarity_on_the_curved_torus.npz'
DEN=2**32


def shape(q,centers,radii):
    """Value, two first derivatives and three second derivatives in periodic material coordinates."""
    columns=[]
    for c,r in zip(centers,radii):
        u=((q-c+.5)%1.-.5)/r
        s=np.maximum(0.,1.-(u*u).sum(1))
        grad=-8*s[:,None]**3*u
        hess=48*s[:,None,None]**2*u[:,:,None]*u[:,None,:]-8*s[:,None,None]**3*np.eye(2)
        for v in (None,0,1):
            f=np.ones(len(q)) if v is None else u[:,v]
            d=np.zeros(2) if v is None else np.eye(2)[v]
            g=f[:,None]*grad+(s**4)[:,None]*d
            h=f[:,None,None]*hess+grad[:,:,None]*d[None,None,:]+d[None,:,None]*grad[:,None,:]
            columns.append(np.stack((r*r*s**4*f,r*g[:,0],r*g[:,1],h[:,0,0],h[:,0,1],h[:,1,1]),axis=1))
    return np.stack(columns,axis=2)


def joined(seq,field):
    rotation=np.eye(3);curves=[]
    for c in seq:
        curve=parent.curve_for(c,field)
        curve.left=curve.left@rotation;curve.delta=curve.delta@rotation;curve.bend=curve.bend@rotation
        if curves and np.max(abs(curve.left-curves[-1].at(1.)))>3.e-10:
            raise ArithmeticError('adjacent material sections failed the global pose test')
        curves.append(curve)
        rotation=Rotation.from_quat(c['outer']).as_matrix()@rotation
    return curves


def candidate(curves,k,basis,controls,initial):
    curve=curves[k]
    start=basis@controls[k]
    if k==0:start=start+initial*curves[0].left
    end=basis@controls[k+1]
    # Controls are installed at the actual shared ends; the old internal curvature term is retained.
    changed=gram.Curve(curve.left+start,curve.left,curve.left+curve.delta+end,0.)
    changed.bend=curve.bend
    return changed


def main():
    ctx.prec=185
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    load=lambda n:json.loads((p/n).read_text())
    check=load('bound_complete_physical_parent.json')
    if check['run']!=ID or check['sha256']!=ZIP:raise ArithmeticError('different actual curved path')
    rec=load(parent.OUT);actual=rec['selected']
    if not rec['finished'] or actual is None:raise ArithmeticError('no accepted curved path')
    row=next(a for a in rec['rounds'] if a['trial']==actual)
    seq=row['arcs'];n=len(seq);ep=row['endpoint']
    with np.load(p/parent.PAR) as z:
        qden=int(z['denominator']);qt=z['q_ticks'].astype('int64').copy()
        for k,c in enumerate(seq):
            if not all(np.array_equal(z[name][k],c[name]) for name in ('rows','inner','outer')):
                raise ArithmeticError('different saved three-section arc')
            if not np.array_equal(z['world_ticks'][k],c.get('world_ticks',np.zeros_like(z['world_ticks'][k]))):
                raise ArithmeticError('different saved interior world field')
        if not np.array_equal(qt,row['with_geometry']['q_ticks']):raise ArithmeticError('different node scale')
    # Reload only the exact section coordinates, using this actual returned artifact as the new immediate parent.
    saved_id,saved_zip=parent.ID,parent.ZIP
    try:
        parent.ID,parent.ZIP=ID,ZIP
        record,ts,g,ref,q,qg,qh,gi,hi,L,jets,vertices,groups,hshape,nets=parent.setup()
    finally:parent.ID,parent.ZIP=saved_id,saved_zip
    if record['source']!=rec['source'] or record['target']!=rec['target']:raise ArithmeticError('other source or tensor')
    first,last=seq[0]['rows'][0],seq[-1]['rows'][-1]
    proof=record['endpoint_proofs'][str((first,last))]
    term=parent.Terminal(nets[vertices[first][1]][0][0],nets[vertices[last][1]][0][-1],proof,g)
    qfun=lambda x:float(np.interp(x,np.linspace(0,n,len(qt)),qt/qden))
    old_diam=arb(ep['diameter']);r=float(np.nextafter(float((old_diam/10).upper()),np.inf))
    terminal_scale=(arb(qden)/int(qt[-1])).sqrt()
    W=joined(seq,phys.Field([L@j[:len(q),1:3] for j in jets],q,'white',L))
    G=joined(seq,phys.Field([j[gi] for j in jets],qg,'geometry'))
    H=joined(seq,phys.Field([j[hi,1:3] for j in jets],qh,'tangent'))
    H0=phys.Periods(H[0].left.reshape(*hshape,2,3)).H
    ranking=[];pooled=[]
    for k,c in enumerate(W):
        for t in np.linspace(0,1,9):
            T=c.at(t);e=np.linalg.eigvalsh(T@T.swapaxes(1,2))/qfun(k+t)
            for score in (1-e[:,0],e[:,1]-1):
                ids=np.argsort(score)[-16:];pooled.extend(ids.tolist())
                ranking.extend((float(score[i]),int(i)) for i in ids)
    centers=[]
    for _,i in sorted(ranking,reverse=True):
        if any(np.linalg.norm((q[i]-c+.5)%1.-.5)<.052 for c in centers):continue
        centers.append(q[i].copy())
        if len(centers)==14:break
    centers=np.asarray(centers);radii=np.full(len(centers),.109375)
    marks=np.asarray([[float(x) for x in a] for a in fit.preserved.__globals__['points']((25,29))],dtype=float)
    if marks.shape!=(725,2):raise ArithmeticError('unexpected exact endpoint mark table')
    ids=np.unique(np.concatenate([v['labels'] for v in proof['signed']])).astype(int)
    # The material table is generated from the same rational labels as Terminal;
    # the extra clearance dominates binary evaluation of those coordinates.
    terminal_allowed=np.array([np.linalg.norm((marks[ids]-c+.5)%1.-.5,axis=1).min()>rr+2**-24
                               for c,rr in zip(centers,radii)])
    ix=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//581)),np.array(pooled,dtype=int)])
    ig=np.arange(0,len(qg),max(1,len(qg)//1181))
    U=L@shape(q,centers,radii)[:,1:3];V=shape(qg,centers,radii);Z=shape(qh,centers,radii)[:,1:3]
    m=U.shape[2];dim=3*m*(n+1)+3;es=dim-2;hs=dim-1;eta=dim-3
    rows=[];rhs=[]
    def add(k,t,x,b,initial,slack=None):
        v=np.zeros(dim);v[3*m*k:3*m*(k+1)]=(1-t)*x.ravel();v[3*m*(k+1):3*m*(k+2)]=t*x.ravel()
        v[eta]=initial
        if slack is not None:v[slack]=-1
        rows.append(v);rhs.append(-float(b))
    for k in range(n):
        for t in np.linspace(0.,1.,5):
            if k and t==0.:continue
            norm=qfun(k+t);T=W[k].at(t)[ix];val,vec=np.linalg.eigh(T@T.swapaxes(1,2))
            F=G[k].at(t)[ig];P=H[k].at(t)
            def first(cols,base):
                return np.concatenate((cols,np.zeros((*cols.shape[:2],3))),axis=2) if k else np.concatenate((cols,(1-t)*base),axis=2)
            # Three auxiliary scalar basis columns are the coordinates of the initial surface.
            # The sum of their diagonal coefficient responses is its uniform scaling derivative.
            for side,sgn in enumerate((-1,1)):
                e=sgn*(val[:,side]/norm-1)
                for i in np.argsort(e)[-20:]:
                    v=vec[i,:,side];tv=v@T[i];dv=v@U[ix[i]]
                    derivative=sgn*2*np.outer(dv,tv)/norm
                    d0=0. if k else sgn*2*(1-t)*float(tv@(v@W[0].left[ix[i]]))/norm
                    add(k,t,derivative,e[i],d0,es)
            coords=first(Z,H[0].left)
            for value,dr,_ in phys.harmonic(P,coords,hshape,H0):
                for sgn in (-1,1):add(k,t,sgn*dr[:m],sgn*(value-1),sgn*np.trace(dr[m:]),hs)
            b=first(V[ig],G[0].left[ig])
            for value,dr,_ in phys.focal_and_pair(F,b,r*np.sqrt(norm),g['fun']):
                add(k,t,dr[:m],value-1.,value+np.trace(dr[m:]))
    bounds=[]
    for j in range(n+1):
        for a in range(m):
            upper=0. if j==0 or j==n and not terminal_allowed[a//3] else .38
            bounds.extend([(-upper,upper)]*3)
    bounds.extend([(-.018,.018),(0.,2.),(0.,2.)])
    banks=[];diag=[]
    for w in (0.,.12,.47):
        obj=np.zeros(dim);obj[es]=1.;obj[hs]=w
        v=linprog(obj,A_ub=np.asarray(rows),b_ub=rhs,bounds=bounds,method='highs')
        diag.append([bool(v.success),str(v.message),v.x[-2:].tolist() if v.success else None])
        if v.success:banks.append((np.rint(DEN*v.x[:eta].reshape(n+1,m,3)).astype(np.int64),int(np.rint(DEN*v.x[eta]))))
    S=dict(source=rec['source'],target=rec['target'],actual_trial=actual,arcs=n,material=len(q),geometry=len(qg),
           directions=diag,selected=-1,rows=[],finished=False)
    def save():
        fit.report(out,OUT,S);np.savez_compressed(out/PAR,centers=centers,radii=radii,denominator=DEN,
            data=np.array([v[0] for v in banks]),initial_similarity_ticks=np.array([v[1] for v in banks],np.int64),
            terminal_allowed=terminal_allowed,selected=S['selected'],scale_ticks=qt,scale_denominator=qden)
    save();div=16;scenarios=[(-1,0)]+[(j,d) for j in range(len(banks)) for d in (1,2,4,8)]
    base=None;best=None
    for idx,(j,d) in enumerate(scenarios):
        C=banks[j][0]/(DEN*d) if j>=0 else np.zeros((n+1,m,3))
        dt=banks[j][1] if j>=0 else 0;fd=d if d else 1;initial=dt/(DEN*fd)
        u=arb(DEN*fd+dt)/(DEN*fd);sign,img=term.price(terminal_scale/u,terminal_scale/u)
        cost=arb(0)
        if j>=0:
            for k,v in enumerate(banks[j][0][-1]):
                cost+=arb(float(radii[k//3]))**2*sum(arb(int(x))**2 for x in v).sqrt()/(DEN*fd)
        image=(u*img-terminal_scale*cost).lower()
        metric=[];obs=[];curves=[];upper=0.
        for k in range(n):
            curve=candidate(W,k,U,C,initial);a,b=gram.windows(curve,div)
            clock=np.array([qfun(k+i/(4*div)) for i in range(4*div+1)])
            elev=np.stack([clock[i:i+5] for i in range(0,len(clock)-1,4)])
            upper=max(upper,float(1-np.min(a[:,:,0]/elev)),float(np.max(a[:,:,1]/elev)-1))
            signs=b/np.array([qfun(k+i/(2*div)) for i in range(2*div+1)])[:,None]
            obs.append([1-float(signs[:,0].min()),float(signs[:,1].max())-1.])
        rr=dict(bank=j,gain_denominator=fd,all_time_material_site_upper=upper,sampled=np.max(obs,axis=0).tolist(),
                initial_similarity=str(u),diameter=str((u*old_diam).upper()),signed=list(map(str,sign)),image=str(image))
        S['rows'].append(rr);save()
        if idx and (upper>=base-1.e-9 or min(sign)<=arb(3)/10 or image<=0):continue
        geo=np.zeros(3);hd=0.;hfar=None
        for k in range(n):
            geom=candidate(G,k,V,C,initial);Hc=candidate(H,k,Z,C,initial)
            for l in range(2*div+1):
                if k and not l:continue
                t=l/(2*div);scale=qfun(k+t)
                measured=parent.sections.geometry(geom.at(t),r*(1+initial)*np.sqrt(scale),g['fun'])
                geo=np.maximum(geo,measured)
                M=phys.Periods(Hc.at(t).reshape(*hshape,2,3)).H
                gap=float(fit.distances(M[None],H0)[0])
                if gap>=hd:hd=gap;hfar=[k,t]
        rr.update(geometry=geo.tolist(),marked_H=hd,largest_period_section=hfar)
        if not idx:
            base=upper;best=upper
            if abs(base-rec['metric_upper'])>1.e-9:raise ArithmeticError(('different retained all-time price',base,rec['metric_upper']))
        elif geo.max()<1 and upper<best-1.e-9:S['selected']=idx;best=upper
        save()
    S['finished']=True;save()
    print('coupled shared physical nodes of the actual curved sections',
        {k:S[k] for k in ('actual_trial','arcs','material','geometry','selected','rows')},flush=True)


if __name__=='__main__':
    main()
