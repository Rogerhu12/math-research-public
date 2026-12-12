"""Change every time knot of the attained physical quintic through one coupled inequality problem."""
from fractions import Fraction
from pathlib import Path
import json
import os
import time
import numpy as np
from flint import ctx
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,coo_matrix,eye,kron,vstack
from direct_accepted_dyadic_world_and_protected_controls import repair,parent,raw_stresses,previous,load_world,inherited_ends
from actual_released_quintic_before_coupling_all_knots import ID,ZIP
from stable_quintic_world_linearisations import LinearizedChords,full_cuts
import actual_rational_signed_end_witnesses as macros
import exact_attained_initial_metric_feet as exact_strain

SH,DEN=repair.SH,repair.DEN
N=3*SH[0]*SH[1]
OUT='joint_all_knot_physical_riesz_directions_on_the_released_quintic_torus.json'
PAR='retained_all_knot_integer_physical_torus_with_its_two_protected_end_landmark_sets.npz'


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


def moving_witness_row(K,tk,hit,r,den=DEN):
    j=int(hit['knot']);w=float(hit['frac'])
    if not 0<=j<len(K)-1 or not 0<=w<=1:raise ValueError('invalid local witness time')
    q=np.array([hit['q']]+([hit['other']] if hit['kind']=='chord' else []))
    B=parent.geom.Basis(q,*SH,2)
    F=(1-w)*B.jets(K[j].astype(float)/den)+w*B.jets(K[j+1].astype(float)/den)
    T=F[0,1:3];G=T@T.T;n=np.cross(*T);n/=np.linalg.norm(n)
    A=np.zeros((1,6,3))
    if hit['kind']=='focal':
        if 'direction' in hit:v=np.asarray(hit['direction'],float)
        else:
            _,_,_,e,dirs=repair.focal_state(F[:1]);v=dirs[0,int(np.abs(e[0]).argmax())]
        v=v/np.linalg.norm(v@T);v2=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
        Y=v2@F[0,3:];sg=np.copysign(1.,n@Y);val=r*sg*(n@Y);tan=v@T
        a=np.linalg.solve(G,T@Y)
        A[0,1:3]=-sg*r*a[:,None]*n[None,:]-2*val*v[:,None]*tan[None,:]
        A[0,3:]=sg*r*v2[:,None]*n[None,:]
        M=repair.load_rows(B,[0],A);b=.991-val
    else:
        d=F[1,0]-F[0,0];ds=d@d;sg=hit['sign']
        if ds<=1e-14:raise ArithmeticError('distinct supplied material feet coincide')
        val=2*r*sg*(n@d)/ds
        a=np.linalg.solve(G,T@d);s=(2*r*sg*n-2*val*d)/ds
        A[0,0]=-s;A[0,1:3]=(-2*r*sg/ds)*a[:,None]*n[None,:]
        E=np.zeros_like(A);E[0,0]=s
        M=repair.load_rows(B,[0],A)+repair.load_rows(B,[1],E);b=.995-val
    return j,w,M,np.array([b])


def price_carried_points(K,tk,records,endpoint,den):
    cap,lower=[Fraction(*endpoint[k])/10 for k in ('D_rational','D_lower_rational')]
    peak=np.zeros(3);fail=[]
    for z in records:
        j,w,M,b=moving_witness_row(K,tk,z,float(cap),den)
        focal=z['kind']=='focal';score=(.991 if focal else .995)-float(b[0]);sign=z.get('sign',0)
        ix=0 if focal else 1 if sign<0 else 2;peak[ix]=max(peak[ix],score)
        if score<.9999999:continue
        if focal:
            # The inherited direction is fixed in this necessary check; it is evaluated on the actual new surface.
            direction=z.get('direction')
            if direction is None:continue
            end={}
        else:direction=[];end=dict(other=z['other'],sign=sign)
        common=(K[j],K[j+1],Fraction(float(w)),z['q'],direction)
        cap_bad=parent.cert.certify_overload(*common,cap,**end)
        if cap_bad:fail.append(dict(knot=j,frac=w,q=z['q'],kind=z['kind'],direction=direction,**end,
                                  genuine=parent.cert.certify_overload(*common,lower,**end)))
    return peak,fail


def store_rows(K,tk,B,C,A,qshape,r,eps,carried,guards):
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
    stable=LinearizedChords(C.x)
    for slot in range(2*len(tk)-1):
        j=min(slot//2,len(tk)-2);w=(slot-2*j)/2.;t=(1-w)*tk[j]+w*tk[j+1]
        j,w=repair.at(t,tk)
        Y=repair.packet(K,t,tk,C,cache);X=repair.packet(K,t,tk,B,cache)
        coeff=((1-w)*K[j]+w*K[j+1])/DEN
        M,b,kinds=full_cuts(Y,C,X,B,wh,r,eps,stable,coeff)
        if slot==len(tk)-1:print("stable signed chord field derivative",stable.audit(Y,C,coeff,r),flush=True)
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
    for hit in carried:
        j,w,M,b=moving_witness_row(K,tk,hit,r)
        add((M,b),csr_matrix((1,N)),j,w)
    for end,first,bound in macros.rows(K,guards,10*r):
        add((end,np.array([bound])),first,len(tk)-2,1.)
    return work,ties,vstack(origin,format='csr'),np.concatenate(rhs)


def covariance(R,S,fine):
    coarse=R@S
    return (coarse@coarse.T+fine*(R@R.T)).tocsr()


def smooth_fine_lattice(shape):
    def axis(n):
        j=np.arange(n);shifts=(-2,-1,0,1,2);a=(1,4,6,4,1)
        return coo_matrix((np.repeat(np.array(a)/16.,n),
                           (np.tile(j,len(a)),np.concatenate([(j+d)%n for d in shifts]))),shape=(n,n)).tocsr()
    return kron(eye(3,format='csr'),kron(axis(shape[0]),axis(shape[1]),format='csr'),format='csr')


def coupled_dual(K,tk,work,ties,origin,b,endpoint_mask,coarse,fine,free_marks,affine_weight=0.,world_den=None,smooth_fine=False):
    # Riesz covariance S S^T + fine I has all physical Cartesian coefficient directions.
    spatial=parent.geom.Basis(parent.points(SH),*coarse,0).b[0].tocsr()
    S=kron(eye(3,format='csr'),spatial,format='csr')
    fine_before=fine
    if smooth_fine:
        from scipy.sparse import hstack
        S=hstack((S,np.sqrt(fine*(63./64))*smooth_fine_lattice(SH)),format='csr')
        fine/=64.
    mask=np.tile(endpoint_mask.ravel(),3)
    def ambient(j):
        if not affine_weight:return None
        # A symmetric linear world field is exactly representable on every complete
        # coefficient net. Centering removes translations and the six columns omit rigid rotations.
        if world_den is None or world_den<=0:raise ValueError('missing physical coefficient unit')
        x=K[j].reshape(-1,3).astype(float)/world_den;x-=x.mean(axis=0)
        modes=[]
        for a,c in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
            v=np.zeros_like(x);v[:,a]=x[:,c]
            if a!=c:v[:,c]=x[:,a]
            rms=np.sqrt(np.mean(np.sum(v*v,axis=1)))
            if rms<=1e-14:raise ArithmeticError('degenerate full spatial affine mode')
            modes.append((affine_weight/rms)*v.T.ravel())
        return np.stack(modes,axis=1)
    def local_cov(j,R):
        gram=covariance(R,S,fine)
        A=ambient(j)
        if A is not None:
            v=R@A;gram+=csr_matrix(v@v.T)
        return gram
    def block(j,all_endpoints=False):
        refs=ties[j];ix=np.concatenate([work[i][0] for i,w in refs])
        Ri=vstack([work[i][1]*w for i,w in refs],format='csr')
        if j in (0,len(tk)-1) and not all_endpoints:Ri=Ri.multiply(mask).tocsr()
        return ix,Ri
    rr=[];cc=[];vv=[];nr=len(b)
    i0,R0=block(0,free_marks)
    # Local time-zero physical variation and the shared comparison tensor act on the same coefficient vector.
    add0=coo_matrix(R0);initial=(origin+coo_matrix((add0.data,(i0[add0.row],add0.col)),shape=origin.shape).tocsr()).tocsr()
    if not free_marks:initial=initial.multiply(mask).tocsr()
    initial.eliminate_zeros();co0=(initial@S).tocsr();cold=co0.T.tocsr();iT=initial.T.tocsr()
    for j in range(1,len(tk)):
        ix,R=block(j);g=local_cov(j,R).tocoo();rr.append(ix[g.row]);cc.append(ix[g.col]);vv.append(g.data)
    H=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(nr,nr)).tocsr()
    del rr,cc,vv
    h0=np.asarray(co0.multiply(co0).sum(1)+fine*initial.multiply(initial).sum(1)).ravel()
    A0=ambient(0);J0=initial@A0 if A0 is not None else None
    if J0 is not None:h0+=(J0*J0).sum(axis=1)
    def project(v,j):
        u=S@(S.T@v)+fine*v
        A=ambient(j)
        if A is not None:u+=A@(A.T@v)
        return u
    # Check by an explicit recomposition and a separate direct dot product before solving either branch.
    test=np.sin(np.arange(nr)*.71)/np.sqrt(nr);body=H@test;direct=np.zeros(nr)
    for j in range(1,len(tk)):
        ix,R=block(j);direct[ix]+=R@project(R.T@test[ix],j)
    err=np.max(abs(direct-body))/max(1.,np.max(abs(body)))
    if err>3e-10:raise ArithmeticError(('full band Riesz adjoint',err))
    ie,old_end=block(len(tk)-1);_,new_end=block(len(tk)-1,True)
    end_delta=local_cov(len(tk)-1,new_end)-local_cov(len(tk)-1,old_end) if free_marks else None
    data=[]
    for release in (False,True):
        entire=bool(release and free_marks)
        diag=H.diagonal()+(h0 if release else 0)
        if entire:diag[ie]+=end_delta.diagonal()
        scale=1/np.sqrt(np.maximum(diag,1.e-20))
        # Rows with zero gradient only add a constant unavoidable debt. They never produce a physical load.
        scale[diag<1.e-20]=0.
        def action(z):
            u=scale*z;v=H@u
            if release:
                v+=co0@(cold@u)+fine*(initial@(iT@u))
                if J0 is not None:v+=J0@(J0.T@u)
            if entire:v[ie]+=end_delta@u[ie]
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
            if not j:
                v=-(S@(cold@lag)+fine*(iT@lag)) if release else np.zeros(N)
                if release and A0 is not None:v-=A0@(J0.T@lag)
            else:
                ix,R=block(j,entire);v=-project(R.T@lag[ix],j)
            if j in (0,len(tk)-1) and not entire:v*=mask
            tmp[j]=world(v);maxsize=max(maxsize,float(np.max(np.linalg.norm(tmp[j],axis=2))))
        gain=min(1.,.009/max(maxsize,1e-23))
        for j in range(len(tk)):field[j]=np.rint(DEN*gain*tmp[j]).astype(np.int32)
        del tmp;Path('all_knot_local_field.npy').unlink(missing_ok=True)
        if (not entire and np.any(field[[-1,0]][:,~endpoint_mask])) or (not release and np.any(field[0])):
            raise ValueError('a protected endpoint coefficient changed')
        g=objective(opt.x)[1];projected=np.where(opt.x>1e-12,g,np.minimum(g,0))
        data.append((field,dict(released=release,all_endpoint_coordinates=entire,rows=nr,physical_dimension=N*len(tk),coarse=list(coarse),fine=fine,
                         active=int(np.count_nonzero(opt.x>1e-12)),iterations=int(opt.nit),optimizer_status=int(opt.status),
                         projected_gradient=float(np.max(abs(projected))),largest_unscaled=maxsize,gain=gain,
                         band_adjoint_discrepancy=float(err),symmetric_world_affine_weight=float(affine_weight),fine_before_filter=float(fine_before),smooth_fine=bool(smooth_fine))))
    return data


def gain_windows(K,tk,field,metric,geometry,ep,guards):
    # Select rational gains on the exact, unrounded line through the two attained integer nets.
    B=parent.geom.Basis(metric,*SH,1);C=parent.geom.Basis(geometry,*SH,2)
    T0=B.jets(K[0].astype(float)/DEN)[:,1:3];V0=B.jets(field[0].astype(float)/DEN)[:,1:3]
    wh=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    R=float(Fraction(*ep['D_rational'])/10)
    spread=np.linalg.norm(np.ptp(field[0].astype(float)/DEN,axis=(0,1)))
    label_sets=[]
    for guard in guards:
        bmark=parent.geom.Basis(np.array(guard['q']),*SH,0)
        w=np.array(guard['weights'],dtype=float);w/=w.sum()
        trajectories=[bmark.jets(z.astype(float)/DEN)[:,0] for z in (K[0],K[-1],field[0],field[-1])]
        label_sets.append((w,guard['sign'],*trajectories))
    ends=parent.geom.Basis(np.array(ep['terminal_pair']),*SH,0)
    terminal=ends.jets(K[-1].astype(float)/DEN)[:,0];de=ends.jets(field[-1].astype(float)/DEN)[:,0]
    M=[];F=[];P=[];cache={};field_cache={};stable=LinearizedChords(geometry)
    from scipy.spatial import cKDTree
    for t in np.unique(np.r_[tk[::3],tk[-1],((tk[1:]+tk[:-1])/2)[::3]]):
        X=repair.packet(K,t,tk,B,cache)[:,1:3]
        # packet caches a knot only inside a single control array.
        dX=repair.packet(field,t,tk,B,field_cache)[:,1:3]
        y=wh@X;lam=np.linalg.eigvalsh(y@y.swapaxes(1,2))
        ix=np.r_[repair.top(1-lam[:,0],9),repair.top(lam[:,1]-1,9)]
        M.append(np.stack((X[ix],dX[ix],T0[ix],V0[ix])))
        Z=repair.packet(K,t,tk,C,cache);dZ=repair.packet(field,t,tk,C,field_cache)
        _,_,normal,k,dirs=repair.focal_state(Z)
        ix=np.r_[repair.top(-k[:,0],6),repair.top(k[:,1],6)]
        F.append(np.stack((Z[ix],dZ[ix])))
        knot,frac=repair.at(t,tk)
        c=((1-frac)*K[knot]+frac*K[knot+1])/DEN
        dc=((1-frac)*field[knot]+frac*field[knot+1])/DEN
        for sign in (-1.,1.):
            P.append(stable.fixed_line(Z,dZ,c,dc,sign,R,6))
    X,dX,T,dT=np.concatenate(M,axis=1);Z,dZ=np.concatenate(F,axis=1)
    foot_signs=np.concatenate([np.full(len(v[1]),v[0]) for v in P]);pt,pv,d,dv,sec,dsec=[np.concatenate([v[j] for v in P]) for j in range(1,7)]
    wh0=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    table=[]
    for num in range(0,321):
        h=num/256.;c=X+h*dX;T1=T+h*dT
        try:
            W=np.linalg.inv(np.linalg.cholesky(T1@T1.swapaxes(1,2)))
            N,e,V=repair.focal_state(Z+h*dZ)[2:]
        except np.linalg.LinAlgError:
            table.append([num,2.,2.,1e4,None,-1.]);continue
        peaks=[]
        for w in (wh0,W):
            g=w@c;v=np.linalg.eigvalsh(g@g.swapaxes(1,2));peaks.append(max(1-v[:,0].min(),v[:,1].max()-1))
        radius=R+h*spread/10
        n=np.cross((pt+h*pv)[:,0],(pt+h*pv)[:,1]);length=np.linalg.norm(n,axis=1)
        if np.min(length)<=1e-14:
            table.append([num,2.,2.,1e4,None,-1.]);continue
        n/=length[:,None];ch=d+h*dv;den_chord=sec+h*dsec
        foot=2*radius*foot_signs*(n*ch).sum(1)/np.maximum((den_chord*den_chord).sum(1),1.e-290)
        geo=max(radius*abs(e).max(),foot.max())
        mark_ratios=[np.sqrt(max(0.,w@macros.poses(x+h*dx,y+h*dy,w,sign)[2]))/(10*radius) for w,sign,x,y,dx,dy in label_sets]
        ratio=min(mark_ratios,default=float('inf'))
        image=(np.linalg.norm((terminal+h*de)[1]-(terminal+h*de)[0])-10*radius)/2
        table.append([num,*map(float,peaks),float(geo),float(ratio) if mark_ratios else None,float(image)])
    g=np.array([z[:4] for z in table])
    good=np.array([v[5]>0 and (v[4] is None or v[4]>.3) for v in table])
    ok=np.flatnonzero((g[:,0]>0)&(g[:,3]<1.)&good)
    choices={256,64,16,4}
    if len(ok):
        for c in (1,2):
            i=int(ok[np.argmin(g[ok,c])]);choices.update((int(g[i,0]),max(1,int(g[i,0])//2)))
    choices.add(int(1+np.argmin(g[1:,3])))
    return sorted(choices),table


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
    K,tk,ep,mask,pick,ref_sha=load_world(p,ID,ZIP);fixed=Initial(K[0])
    g=np.vstack([parent.points((47,53),.413),parent.points((39,47),.827)])
    m=np.vstack([parent.points((47,51),.237),parent.points((41,43),.683)])
    fg=np.vstack([g,parent.points((61,67),.393),parent.points((59,65),.817)])
    fm=np.vstack([m,parent.points((61,63),.473),parent.points((57,67),.714)])
    extra=[];carried=[]
    wp=p/'continuous_focal_and_double_normal_audit_of_the_attained_second_torus.json'
    if wp.exists():
        wr=json.loads(wp.read_text())
        if wr['source']!=previous.ID:raise ValueError('unrelated moving foot record')
        rows=sorted(wr.get('witnesses',[]),key=lambda z:-z['price'])
        seen=set()
        for z in rows:
            key=(z['knot'],z['kind'],z.get('sign',0))
            if key in seen:continue
            seen.add(key);carried.append(z)
            if len(carried)>=96:break
        for z in carried:
            extra.append(z['q'])
            if 'other' in z:extra.append(z['other'])
    if extra:g=np.vstack((g,np.array(extra)));fg=np.vstack((fg,np.array(extra)))
    unique=lambda a:np.unique(a,axis=0)
    g=unique(g);fg=unique(fg)
    B=parent.geom.Basis(m,*SH,1);C=parent.geom.Basis(g,*SH,2)
    shape=(25,29);A=parent.geom.Basis(parent.points(shape,.317),*SH,1)
    r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    prev=json.loads((p/previous.OUT).read_text());rec=prev['trials'][pick if pick is not None else 0]
    eps=max(.002,max(rec['spectrum'][1])-.018)
    if (p/OUT).exists():
        checkpoint=json.loads((p/OUT).read_text())
        if (checkpoint['source'],checkpoint['source_zip'],checkpoint['selected_parent'],checkpoint['reference'])!=(ID,ZIP,pick,ref_sha):
            raise ArithmeticError('saved search used a different actual parent')
        if checkpoint['trials'] or checkpoint['finished'] or len(checkpoint['checks'])!=2:
            raise ArithmeticError('unexpected completed gain before this recovery')
        guards=checkpoint['reconstructed_end_witnesses']
        fresh=all(Fraction(*z['absolute'])>Fraction(3,10)*Fraction(*ep['D_rational']) for z in guards)
        if fresh!=checkpoint['all_signed_labels_free'] or int((~mask).sum())!=checkpoint['endpoint_mask']:
            raise ArithmeticError('the endpoint proof or the protected set changed')
        proposals=[]
        for i,d in enumerate(checkpoint['checks']):
            with np.load(p/('all_coupled_knot_direction_%d.npz'%i),allow_pickle=False) as saved:
                if int(saved['source'])!=ID or int(saved['denominator'])!=DEN or not np.array_equal(saved['times'],tk):
                    raise ArithmeticError('saved world field does not use this time grid and parent')
                z=saved['field']
            if z.shape!=K.shape or z.dtype!=np.int32 or (not d['all_endpoint_coordinates'] and np.any(z[[0,-1]][:,~mask])):
                raise ArithmeticError('different world controls or protected material marks')
            proposals.append((z,d))
        S=dict(checkpoint,recovered_direction_archive=16593670377)
        save=lambda:(o/OUT).write_text(json.dumps(S));save()
        print('saved complete physical fields and marks restored',len(proposals),[int(np.count_nonzero(z)) for z,_ in proposals],flush=True)
    else:
        guards=macros.labels(K,Fraction(*ep['D_rational']))
        fresh=all(Fraction(*z['absolute'])>Fraction(3,10)*Fraction(*ep['D_rational']) for z in guards)
        print('directly reconstructed rational signed motions of the two physical ends',[z['absolute'] for z in guards],fresh,flush=True)
        work,ties,origin,b=store_rows(K,tk,B,C,A,shape,r,eps,carried,guards if fresh else [])
        proposals=coupled_dual(K,tk,work,ties,origin,b,mask,(21,23),.0008,fresh)
        del work,ties,origin,b
        S=dict(source=ID,source_zip=ZIP,selected_parent=pick,reference=ref_sha,endpoint_mask=int((~mask).sum()),
               threshold=float(eps),reconstructed_end_witnesses=guards,all_signed_labels_free=fresh,active_extra_sites=len(extra),checks=[d for _,d in proposals],trials=[],finished=False)
        save=lambda:(o/OUT).write_text(json.dumps(S));save()
        for i,(z,d) in enumerate(proposals):
            np.savez_compressed(o/('all_coupled_knot_direction_%d.npz'%i),field=z,times=tk,denominator=DEN,source=ID)
    parent.cert.prepare()
    times=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(89)+.554)/89,(np.arange(107)+.347)/107])
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(97)+.671)/97,(np.arange(109)+.831)/109])
    Bm=parent.geom.Basis(unique(np.vstack((fm,parent.points((53,59),.238)))),*SH,1)
    Bg=parent.geom.Basis(unique(np.vstack((fg,parent.points((53,59),.238)))),*SH,2)
    keys=[[-1,0]];S['gain_denominator']=256;S['sampled_gain_windows']=[];ranked=[]
    for i,(z,d) in enumerate(proposals):
        if not np.any(z):
            ranked.append([]);S['sampled_gain_windows'].append([]);continue
        gains,table=gain_windows(K,tk,z,m,g,ep,guards if fresh else [])
        ranked.append(sorted(gains,key=lambda n:(table[n][3]>=1,table[n][2],table[n][1])))
        S['sampled_gain_windows'].append(table)
    for j in range(max(map(len,ranked))):
        for i,gains in enumerate(ranked):
            if j<len(gains):keys.append([i,gains[j]])
    S['keys']=keys;S['grid']=[len(times),len(Bm.x),len(gt),len(Bg.x)]
    best=[np.inf,np.inf];selected=[None,None];dur=[];S['evaluated']=[];save()
    deadline=float(os.environ['BOUR_SCIENCE_START'])+320*60
    for h,(i,numerator) in enumerate(keys):
        if h>0 and time.time()+max([120.,*dur[-3:]])*1.15>deadline:break
        started=time.time()
        if i<0:changed=K;end=ep;active_den=DEN
        else:
            field=proposals[i][0];active_den=DEN*256
            changed=256*K+int(numerator)*field.astype(np.int64)
            if np.abs(changed).max()>=2**53:raise OverflowError('changed physical controls no longer binary64-exact')
            repair.DEN=parent.cert.DEN=active_den
            if proposals[i][1]['all_endpoint_coordinates']:
                end=macros.end_bounds(changed,ep,guards)
            elif np.any(changed[0]!=256*K[0]):
                end=inherited_ends(ep,changed)
            else:end=ep
        tr=dict(key=[i,numerator],endpoint=end);S['trials'].append(tr)
        if not end['valid']:
            S['evaluated'].append(h);save();continue
        try:price=repair.actual_prices(changed,tk,fixed,Bm,Bg,times,gt,end)
        except (np.linalg.LinAlgError,FloatingPointError) as err:
            if not h:raise
            tr['invalid_immersion']=str(err);S['evaluated'].append(h);save();continue
        except ValueError as err:
            if not h or 'coincident distinct sites' not in str(err):raise
            tr['invalid_immersion']=str(err);S['evaluated'].append(h);save();continue
        tr.update(price)
        carried_peak,exact_fail=price_carried_points(changed,tk,carried,end,active_den)
        tr['geometry']=np.maximum(tr['geometry'],carried_peak).tolist()
        tr['carried_exact_overloads']=exact_fail
        try:tr['period_area_and_affinity_offsets']=actual_laws(changed,tk,A,shape)
        except RuntimeError as err:
            if 'harmonic solve' not in str(err):raise
            tr['period_solve_error']=str(err)
        peaks=list(map(max,tr['spectrum']))
        if not h:baseline=peaks
        else:
            if np.array_equal(changed,256*K):raise ValueError('repeated zero direction')
            for k in range(2):
                if not exact_fail and max(tr['geometry'])<1 and peaks[k]<min(baseline[k]-1e-9,best[k]):
                    best[k]=peaks[k];selected[k]=h
                    name=PAR if k==1 else 'retained_all_knot_world_against_the_unchanged_parent_initial_metric.npz'
                    np.savez_compressed(o/name,controls=changed,times=tk,denominator=active_den,source=ID,choice=h,ref=ref_sha)
        S['evaluated'].append(h);dur.append(time.time()-started)
        S.update(selected_fixed=selected[0],selected_own=selected[1]);save()
        print('actual all-knot candidate',h,i,numerator,peaks,tr['geometry'],len(exact_fail),selected,flush=True)
    S.update(selected_fixed=selected[0],selected_own=selected[1],finished=len(S['evaluated'])==len(keys),closed_checkpoint=True);save()
    S['exact_registered_spectral_witnesses']={}
    for k,h in enumerate(selected):
        if h is None or time.time()+160>deadline:continue
        name=PAR if k==1 else 'retained_all_knot_world_against_the_unchanged_parent_initial_metric.npz'
        with np.load(o/name,allow_pickle=False) as checkpoint:
            C=checkpoint['controls'];nd=int(checkpoint['denominator'])
        S['exact_registered_spectral_witnesses'][str(k)]=exact_strain.search(C,tk,nd,C[0] if k else K[0],nd if k else DEN)
        save()
    print('joint initial arrow and independently variable world at every true knot',S['grid'],S['checks'],selected,
          [(i,tr.get('spectrum'),tr.get('geometry'),tr['endpoint']['valid']) for i,tr in enumerate(S['trials'])],flush=True)


if __name__=='__main__':main()
