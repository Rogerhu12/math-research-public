"""Change every time knot of the attained physical quintic through one coupled inequality problem."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import ctx
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,coo_matrix,eye,kron,vstack
from released_end_quintic_contact_solver import repair,parent,raw_stresses
import released_end_quintic_contact_solver as previous
from actual_released_quintic_before_coupling_all_knots import ID,ZIP

SH,DEN=repair.SH,repair.DEN
N=3*SH[0]*SH[1]
OUT='joint_all_knot_physical_riesz_directions_on_the_released_quintic_torus.json'
PAR='retained_all_knot_integer_physical_torus_with_its_two_protected_end_landmark_sets.npz'


def restore(p):
    binding=json.loads((p/'bound_complete_physical_parent.json').read_text())
    rec=json.loads((p/previous.OUT).read_text())
    old,oldzip=previous.ID,previous.ZIP
    if (binding['run'],binding['sha256'])!=(ID,ZIP) or rec['source']!=old or not rec['finished']:
        raise ValueError('different physical quintic parent')
    try:
        previous.ID,previous.ZIP=ID,ZIP
        W,cfg,marks,source,K,tk,ep,pc=previous.restore(p)
    finally:previous.ID,previous.ZIP=old,oldzip
    pick=rec['selected']
    if pc!=rec['parent']:raise ValueError('different attained knot history')
    if pick is not None:
        tr=rec['trials'][pick]
        if not tr['endpoint']['valid'] or max(tr['geometry'])>=1:raise ValueError('invalid stored parent')
        with np.load(p/previous.PAR,allow_pickle=False) as z:
            if int(z['source'])!=old or int(z['denominator'])!=DEN or int(z['choice'])!=pick or str(z['ref'])!=W.raw[4].sha or not np.array_equal(z['times'],tk):
                raise ValueError('different retained field')
            K=z['controls'].copy()
        ep=tr['endpoint']
    return W,cfg,marks,source,K,tk,ep,pick


def flat(x):
    return x.transpose(2,0,1).reshape(-1)


def world(x):
    return x.reshape(3,*SH).transpose(1,2,0)


def law_matrix(T,B,shape):
    values,stress=raw_stresses(T,shape)
    rows=[(B.b[1].T@v[:,0]+B.b[2].T@v[:,1]).T.reshape(-1) for v in stress]
    return values,csr_matrix(np.asarray(rows))


def metric_reference(T,T0,W,B,eps):
    z=W@T;e,U=np.linalg.eigh(z@z.swapaxes(1,2));out=[]
    for j,sign in ((0,-1.),(1,1.)):
        ids=repair.top(sign*(e[:,j]-1),10)
        v=np.einsum('pi,pij->pj',U[ids,:,j],W[ids])
        u=np.einsum('pi,pic->pc',v,T0[ids]);weights=np.zeros((len(ids),3,3))
        weights[:,1:]=-2*sign*(1+sign*eps)*v[:,:,None]*u[:,None,:]
        out.append(repair.load_rows(B,ids,weights))
    return vstack(out,format='csr')


def store_rows(K,tk,B,C,A,qshape,r,eps):
    initial=B.jets(K[0].astype(float)/DEN)[:,1:3];wh=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    v0,L0=law_matrix(A.jets(K[0].astype(float)/DEN)[:,1:3],A,qshape)
    scale=np.r_[1/max(.1,v0[0]),1/max(.1,v0[1]),1/np.sqrt(v0[1]*v0[3]),1/max(.1,v0[3]),1.]
    work=[];ties=[[] for v in tk];origin=[];rhs=[];offset=0;cache={}
    def add(q0,q1,j,w):
        nonlocal offset
        rows,b=q0;m=q1
        nr=len(b);ix=np.arange(offset,offset+nr,dtype=np.int32);offset+=nr
        index=len(work);work.append((ix,rows));origin.append(m);rhs.append(b)
        if w<1:ties[j].append((index,1.-w))
        if w>0:ties[j+1].append((index,w))
    for slot in range(2*len(tk)-1):
        j=min(slot//2,len(tk)-2);w=(slot-2*j)/2.;t=(1-w)*tk[j]+w*tk[j+1]
        Y=repair.packet(K,t,tk,C,cache);X=repair.packet(K,t,tk,B,cache)
        M,b,kinds=repair.cuts(Y,C,X,B,wh,r,eps)
        metric=np.flatnonzero(np.array(kinds)=='spectrum')
        if len(metric)!=20 or np.any(np.diff(metric)!=1):raise ValueError('unexpected spectral rows')
        first=int(metric[0]);last=int(metric[-1])+1
        R=vstack([csr_matrix((first,N)),metric_reference(X[:,1:3],initial,wh,B,eps),csr_matrix((len(b)-last,N))],format='csr')
        if slot==len(tk)-1:
            q=parent.points(SH)
            a=.004*np.stack([np.sin(2*np.pi*(q[:,0]+(i+1)*q[:,1])+.12*i) for i in range(3)],axis=1).reshape(*SH,3)
            v=.003*np.stack([np.cos(2*np.pi*((i+1)*q[:,0]+q[:,1])+.23*i) for i in range(3)],axis=1).reshape(*SH,3)
            U=B.jets(a)[:,1:3];V=B.jets(v)[:,1:3];zt=wh@X[:,1:3]
            ev,axes=np.linalg.eigh(zt@zt.swapaxes(1,2));der=[]
            for ii,sg in ((0,-1.),(1,1.)):
                ix=repair.top(sg*(ev[:,ii]-1),10)
                axis=np.einsum('pi,pij->pj',axes[ix,:,ii],wh[ix])
                def signed(z):
                    current=np.einsum('pi,pic->pc',axis,X[ix,1:3]+z*U[ix])
                    start=np.einsum('pi,pic->pc',axis,initial[ix]+z*V[ix])
                    return sg*((current*current).sum(1)-(1+sg*eps)*(start*start).sum(1))
                h=2**-15;der.extend((signed(h)-signed(-h))/(2*h))
            linear=M[metric]@flat(a)+R[metric]@flat(v)
            error=np.max(abs(linear-der)/np.maximum(1.,abs(linear)))
            if error>2e-8:raise ArithmeticError(('own initial and later physical row',error))
            print('both true worlds in the active spectral row derivative',float(error),flush=True)
        if slot%24==0 or slot==2*len(tk)-2:
            H=repair.packet(K,t,tk,A,cache)[:,1:3]
            v,L=law_matrix(H,A,qshape);err=(v-v0)*scale
            # Both signs remain available, with the same initial area, two true harmonic forms and affinity.
            l=L.multiply(scale[:,None]);l0=L0.multiply(scale[:,None]);bound=np.maximum(.00050,.985*abs(err))
            M=vstack([M,l,-l],format='csr');R=vstack([R,-l0,l0],format='csr');b=np.r_[b,bound-err,bound+err]
        add((M,b),R,j,w)
    return work,ties,vstack(origin,format='csr'),np.concatenate(rhs)


def covariance(R,S,fine):
    coarse=R@S
    return (coarse@coarse.T+fine*(R@R.T)).tocsr()


def coupled_dual(K,tk,work,ties,origin,b,endpoint_mask,coarse,fine):
    # Riesz covariance S S^T + fine I has all physical Cartesian coefficient directions.
    spatial=parent.geom.Basis(parent.points(SH),*coarse,0).b[0].tocsr()
    S=kron(eye(3,format='csr'),spatial,format='csr')
    mask=np.tile(endpoint_mask.ravel(),3)
    def block(j):
        refs=ties[j];ix=np.concatenate([work[i][0] for i,w in refs])
        Ri=vstack([work[i][1]*w for i,w in refs],format='csr')
        if j in (0,len(tk)-1):Ri=Ri.multiply(mask).tocsr()
        return ix,Ri
    rr=[];cc=[];vv=[];nr=len(b)
    i0,R0=block(0)
    # Local time-zero physical variation and the shared comparison tensor act on the same coefficient vector.
    add0=coo_matrix(R0);initial=(origin+coo_matrix((add0.data,(i0[add0.row],add0.col)),shape=origin.shape).tocsr()).multiply(mask).tocsr()
    initial.eliminate_zeros();co0=(initial@S).tocsr();cold=co0.T.tocsr();iT=initial.T.tocsr()
    for j in range(1,len(tk)):
        ix,R=block(j);g=covariance(R,S,fine).tocoo();rr.append(ix[g.row]);cc.append(ix[g.col]);vv.append(g.data)
    H=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(nr,nr)).tocsr()
    del rr,cc,vv
    h0=np.asarray(co0.multiply(co0).sum(1)+fine*initial.multiply(initial).sum(1)).ravel()
    def project(v):
        return S@(S.T@v)+fine*v
    # Check by an explicit recomposition and a separate direct dot product before solving either branch.
    test=np.sin(np.arange(nr)*.71)/np.sqrt(nr);body=H@test;direct=np.zeros(nr)
    for j in range(1,len(tk)):
        ix,R=block(j);direct[ix]+=R@project(R.T@test[ix])
    err=np.max(abs(direct-body))/max(1.,np.max(abs(body)))
    if err>3e-10:raise ArithmeticError(('full band Riesz adjoint',err))
    data=[]
    for release in (False,True):
        diag=H.diagonal()+(h0 if release else 0)
        scale=1/np.sqrt(np.maximum(diag,1.e-20))
        # Rows with zero gradient only add a constant unavoidable debt. They never produce a physical load.
        scale[diag<1.e-20]=0.
        def action(z):
            u=scale*z;v=H@u
            if release:v+=co0@(cold@u)+fine*(initial@(iT@u))
            return scale*v
        def objective(z):
            a=action(z)+.0007*z;d=scale*b
            return .5*np.dot(z,a)+np.dot(z,d),a+d
        opt=minimize(objective,np.zeros(nr),jac=True,bounds=[(0.,None)]*nr,method='L-BFGS-B',
                     options=dict(maxiter=150,maxcor=9,ftol=4e-13,gtol=2e-8,maxls=22))
        lag=scale*opt.x
        field=np.zeros(K.shape,dtype=np.int32)
        maxsize=0.;tmp=np.lib.format.open_memmap('all_knot_local_field.npy',mode='w+',dtype='<f8',shape=K.shape)
        for j in range(len(tk)):
            if not j:v=-(S@(cold@lag)+fine*(iT@lag))*mask if release else np.zeros(N)
            else:
                ix,R=block(j);v=-project(R.T@lag[ix])
                if j==len(tk)-1:v*=mask
            tmp[j]=world(v);maxsize=max(maxsize,float(np.max(np.linalg.norm(tmp[j],axis=2))))
        gain=min(1.,.009/max(maxsize,1e-23))
        for j in range(len(tk)):field[j]=np.rint(DEN*gain*tmp[j]).astype(np.int32)
        del tmp;Path('all_knot_local_field.npy').unlink(missing_ok=True)
        if np.any(field[[-1,0]][:,~endpoint_mask]) or (not release and np.any(field[0])):
            raise ValueError('a protected endpoint coefficient changed')
        g=objective(opt.x)[1];projected=np.where(opt.x>1e-12,g,np.minimum(g,0))
        data.append((field,dict(released=release,rows=nr,physical_dimension=N*len(tk),coarse=list(coarse),fine=fine,
                         active=int(np.count_nonzero(opt.x>1e-12)),iterations=int(opt.nit),optimizer_status=int(opt.status),
                         projected_gradient=float(np.max(abs(projected))),largest_unscaled=maxsize,gain=gain,
                         band_adjoint_discrepancy=float(err))))
    return data


class Initial:
    def __init__(self,C):self.C=C.astype(float)/DEN
    def at(self,q):
        T=parent.geom.Basis(q,*SH,1).jets(self.C)[:,1:3]
        return T@T.swapaxes(1,2)


def actual_laws(K,tk,A,shape):
    base=None;values=[]
    cache={}
    for t in np.unique(np.r_[tk[::19],tk[-1],(np.arange(17)+.451)/17]):
        T=repair.packet(K,t,tk,A,cache)[:,1:3];v,_=raw_stresses(T,shape)
        if base is None:base=v
        values.append([float(t),*map(float,v-base)])
    return values


def main():
    ctx.prec=180;parent.cert.DEN=DEN
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,cfg,marks,source,K,tk,ep,pick=restore(p);hist=W.raw[4];fixed=Initial(K[0])
    g,m,fg,fm=repair.choose_sites(W,cfg,source)
    extra=[]
    wp=p/'continuous_focal_and_double_normal_audit_of_the_attained_second_torus.json'
    if wp.exists():
        wr=json.loads(wp.read_text())
        if wr['source']!=previous.ID:raise ValueError('unrelated moving foot record')
        rows=sorted(wr.get('witnesses',[]),key=lambda z:-z['price'])[:48]
        for z in rows:
            extra.append(z['q'])
            if 'other' in z:extra.append(z['other'])
    if extra:g=np.vstack((g,np.array(extra)));fg=np.vstack((fg,np.array(extra)))
    unique=parent.old.parent.aff.mob.sw.fit.unique_rows
    g=unique(g);fg=unique(fg)
    B=parent.geom.Basis(m,*SH,1);C=parent.geom.Basis(g,*SH,2)
    shape=(25,29);A=parent.geom.Basis(parent.points(shape,.317),*SH,1)
    labels=np.unique(np.concatenate([v['labels'] for v in W.raw[5]['signed']]))
    fixed_points=np.vstack((marks[labels],ep['terminal_pair']));E=parent.geom.Basis(fixed_points,*SH,0)
    mask=np.ones(SH,bool);mask.reshape(-1)[np.unique(E.b[0].indices)]=False
    r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    prev=json.loads((p/previous.OUT).read_text());rec=prev['trials'][pick if pick is not None else 0]
    eps=max(.002,max(rec['spectrum'][1])-.018)
    work,ties,origin,b=store_rows(K,tk,B,C,A,shape,r,eps)
    proposals=coupled_dual(K,tk,work,ties,origin,b,mask,(21,23),.0008)
    del work,ties,origin,b
    S=dict(source=ID,source_zip=ZIP,selected_parent=pick,reference=hist.sha,endpoint_mask=int((~mask).sum()),
           threshold=float(eps),active_extra_sites=len(extra),checks=[d for _,d in proposals],trials=[],finished=False)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    for i,(z,d) in enumerate(proposals):
        np.savez_compressed(o/('all_coupled_knot_direction_%d.npz'%i),field=z,times=tk,denominator=DEN,source=ID)
    parent.cert.prepare()
    times=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,W.raw[7][::5],(np.arange(107)+.347)/107])
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,W.raw[8][::4],(np.arange(109)+.831)/109])
    Bm=parent.geom.Basis(unique(np.vstack((fm,parent.points((53,59),.238)))),*SH,1)
    Bg=parent.geom.Basis(unique(np.vstack((fg,parent.points((53,59),.238)))),*SH,2)
    keys=[[-1,0]]+[[i,d] for i in range(len(proposals)) for d in (1,2,4,8,16)]
    S['keys']=keys;S['grid']=[len(times),len(Bm.x),len(gt),len(Bg.x)]
    best=[np.inf,np.inf];selected=[None,None]
    for h,(i,div) in enumerate(keys):
        if i<0:changed=K;end=ep
        else:
            field=proposals[i][0];changed=K+np.rint(field/div).astype(np.int64)
            if np.any(changed[0]!=K[0]):
                cap=parent.cert.diameter(changed[0]);end=parent.cert.endpoints(changed[0],changed[-1],marks,W.raw[5]['signed'],cap)
                low,pair=parent.cert.diameter_lower(changed[0]);end['D_lower_rational']=[low.numerator,low.denominator];end['D_lower_witness']=pair
            else:end=ep
        tr=dict(key=[i,div],endpoint=end);S['trials'].append(tr)
        if not end['valid']:save();continue
        price=repair.actual_prices(changed,tk,fixed,Bm,Bg,times,gt,end);tr.update(price)
        tr['period_area_and_affinity_offsets']=actual_laws(changed,tk,A,shape)
        peaks=list(map(max,tr['spectrum']))
        if not h:baseline=peaks
        else:
            if np.array_equal(changed,K):raise ValueError('repeated zero direction')
            for k in range(2):
                if max(tr['geometry'])<1 and peaks[k]<min(baseline[k]-1e-9,best[k]):
                    best[k]=peaks[k];selected[k]=h
                    name=PAR if k==1 else 'retained_all_knot_world_against_the_unchanged_parent_initial_metric.npz'
                    np.savez_compressed(o/name,controls=changed,times=tk,denominator=DEN,source=ID,choice=h,ref=hist.sha)
        save()
    S.update(selected_fixed=selected[0],selected_own=selected[1],finished=True);save()
    print('joint initial arrow and independently variable world at every true knot',S['grid'],S['checks'],selected,
          [(i,tr.get('spectrum'),tr.get('geometry'),tr['endpoint']['valid']) for i,tr in enumerate(S['trials'])],flush=True)


if __name__=='__main__':main()
