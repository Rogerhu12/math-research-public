"""Change the accepted positive-affinity torus by globally invertible nonorthogonal spatial potential fields."""
from pathlib import Path
import json

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from scipy.spatial import cKDTree

import genuine_all_knot_world_after_a_continuously_certified_affine_change as parent
import directed_equal_area_post_affinities as area
import physical_potential_ridges_with_two_normal_windows as ridge
from selected_covered_positive_post_affine_torus_for_integrable_spatial_fields import ID,ZIP

fit=parent.fit;reg=parent.portable.saved.reg;A=ridge.A
DEN=2**23;TRUST=.14;M,N=ridge.M,ridge.N
OUT='nonorthogonal_integrable_world_fields_on_the_accepted_full_tube_affine_torus.json'
PAR='selected_physical_potential_ridges_on_the_exact_affine_torus_movie.npz'


def sparse_cubics(x):
    u=np.asarray(x)/ridge.WIDTH;k=np.floor(u).astype(int);z=u-k
    ix=k[...,None]+np.arange(-1,3)-ridge.CENTERS[0]
    w=np.stack(((1-z)**3,4-6*z*z+3*z**3,1+3*z+3*z*z-3*z**3,z**3),axis=-1)/6
    return np.clip(ix,0,N-1),w*((ix>=0)&(ix<N))


def physical_gram(T,x,c):
    ix,w=sparse_cubics(x@A.T)
    f=np.sum(w*c[np.arange(M)[None,:,None],ix],axis=-1)
    V=T+(T@A.T*f[:,None,:])@A
    return V@V.swapaxes(1,2)


def marked_derivatives(T,x):
    H=parent.aff.Periods(T);v=np.einsum('...ik,ak->a...i',T,A)
    dg=2*v[..., :, None]*v[..., None, :]
    tr=np.einsum('...ij,a...ji->a...',H.inverse,dg)
    dc=.5*tr[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@dg@H.inverse)
    dh=H.D.swapaxes(-1,-2)@dc@H.D
    half=.5*np.trace(np.linalg.inv(H.H)@dh,axis1=-2,axis2=-1)
    effect=np.stack((dh[...,0,0]/H.H[0,0]-half,(dh[...,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
    ix,w=sparse_cubics(x@A.T);J=np.zeros((2,M,N));d=np.prod(T.shape[:2])
    for k in range(2):
        for a in range(M):np.add.at(J[k,a],ix[:,:,a].ravel(),(effect[k,a,...,None]*w[:,:,a]/d).ravel())
    return parent.parent.coordinates(H.H),J


def geometry_rows(F,r):
    X=F[:,0];T=F[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    b=np.einsum('nac,nc->na',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    vv,E=np.linalg.eigh(W@b@W.swapaxes(1,2))
    for k in range(2):
        for i in np.argsort(abs(vv[:,k]))[-5:]:
            e=E[i,:,k]@W[i]@T[i]
            yield from ridge.focal_windows(X[i],n[i],e/np.linalg.norm(e),vv[i,k],r,TRUST)
    tree=cKDTree(X)
    for sg in (-1,1):
        _,ix=tree.query(X+sg*r*n,k=3)
        qi=np.broadcast_to(np.arange(len(X))[:,None],ix.shape);keep=qi!=ix
        q=qi[keep];p=ix[keep];d=X[p]-X[q];dd=np.einsum('ni,ni->n',d,d)
        if min(dd)<=0:raise ArithmeticError('duplicate physical geometry site')
        ratio=2*r*abs(np.einsum('ni,ni->n',n[q],d))/dd
        for i in np.argsort(ratio)[-8:]:yield from ridge.pair_windows(X[q[i]],X[p[i]],n[q[i]],r,TRUST)


def main():
    ctx.prec=180;prev=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((prev/name).read_text())
    binding=read('bound_complete_physical_parent.json');pr=read(parent.OUT);covered=read(parent.cover.OUT)
    original=read(parent.parent.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or pr['selected'] is None or not covered['all_332_proved']:
        raise ArithmeticError('a genuinely accepted full-tube parent is required')
    rec=pr['iterations'][pr['selected']];ep=original['endpoint']
    model,view=parent.portable.load(prev/parent.cover.PAR);ts=model.ts
    with np.load(prev/parent.PAR) as z:
        if str(z['parent'])!=fit.digest(model.K) or str(z['tensor'])!=view['reference_sha']:
            raise ArithmeticError('different initial world or fixed metric')
        oldt=z['clock'].copy();atoms=z['atom'].copy();oldC=z['nonnegative_weights'].copy()
        cden=int(z['denominator']);beta=int(z['square_scale'])
    if beta/cden!=rec['initial_square'] or np.any(oldC[0]) or oldC.min()<0:raise ArithmeticError('invalid reopened affine path')
    mat=lambda t:np.eye(3)*beta/cden+sum(w*np.einsum('a,aij->ij',oldC[k]/cden,atoms) for k,w in parent.interpolate(t,oldt))
    # The Cholesky gauge is a continuous world rigid rotation of the actual original square-root gauge.
    def state(t):
        env,P,b,s=model.state(float(t))
        return env,P,b,s,np.linalg.cholesky(mat(float(t)))
    labels,marks,_=area.endpoints(model,ep)
    tensors=[]
    for k in (0,-1):
        exact=np.array([[arb(int(beta))*int(i==j)/cden for j in range(3)] for i in range(3)],object)
        for j,c in enumerate(oldC[k]):
            if c:exact+=np.array([[arb(int(round(2*x)))*int(c)/(2*cden) for x in row] for row in atoms[j]],object)
        tensors.append(area.directed_cholesky(exact))
    marks=[marks[k]@tensors[i] for i,k in enumerate((0,-1))]
    btail=[arb(int(v))/int(model.g['maps']['denominator']) for v in model.g['maps']['centers'][-1]]
    ends=[np.asarray(area.epcheck.transformed(area.epcheck.at(model.K[-1],q,reg.DEN),btail),object)@tensors[-1] for q in ep['terminal_chord_labels']]
    Draw=(arb(beta)/cden).sqrt()*arb(ep['raw_diameter'])
    sl,su=map(arb,ep['relative_scales'])
    def endpoints(C):
        if np.any(C[0]>0):raise ArithmeticError('initial contraction certificate')
        X=[np.array([ridge.directed_xyz(z,C[k],DEN) for z in marks[i]],object) for i,k in enumerate((0,-1))]
        signs=[]
        for row,sg in zip(ep['signed'],(1,-1)):
            ix=[labels.index(int(a)) for a in row['labels']]
            aa,bb,v=area.epcheck.quadratic(X[0][ix].tolist(),X[1][ix].tolist(),
                      dict(labels=list(range(len(ix))),weights=row['weights'],sign=sg))
            opt=v/bb
            if opt<sl:val=aa+bb*sl**2-2*v*sl
            elif opt>su:val=aa+bb*su**2-2*v*su
            else:val=aa-v*v/bb
            signs.append((val.sqrt()/Draw).lower() if val>0 else arb(0))
        d=ridge.directed_xyz(ends[0],C[-1],DEN)-ridge.directed_xyz(ends[1],C[-1],DEN)
        image=(arb(ep['physical_s0'][0])*(sl*(d@d).sqrt()-Draw)/2).lower()
        return dict(valid=bool(min(signs)>arb(3)/10 and image>0),signed=list(map(str,signs)),image=str(image),
                    initial_diameter_upper=rec['bounds']['initial_upper'])
    times=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[1:]+ts[:-1])/2,(np.arange(151)+.371)/151])
    knots=np.unique(np.r_[ts[[0,1,2,4,8,20,46,80,125,164,210,265,298,315,327,330,332]],view['actual_hotspots'][:3,0]])
    block=M*N;K=len(knots);dim=K*block;total=2*dim+K*M+2
    pos=np.memmap('positive-affine-positions.bin',dtype='f8',mode='w+',shape=(len(times),len(view['price_material']),3))
    tang=np.memmap('positive-affine-material-tangents.bin',dtype='f8',mode='w+',shape=(*pos.shape[:2],2,3))
    Wref=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']));q=view['price_material'];zero=np.zeros((K,M,N))
    for j,t in enumerate(times):
        env,P,b,s,L=state(t);z,J,_=model.material(q,float(t),env)
        F=reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(P),b)@L
        pos[j]=F[:,0];tang[j]=s*(J@F[:,1:3])
    S=dict(world=pr['world'],target=view['reference_sha'],parent_iteration=pr['selected'],time_count=len(times),
           material_count=len(q),independent_world_directions=M,steps=[],selected=None,finished=False)
    controls=[]
    def save():
        fit.report(o,OUT,S)
        if controls:np.savez_compressed(o/'all_measured_finite_potential_ridge_directions.npz',coefficients=np.array(controls),knots=knots,den=DEN)
    coef=lambda C,t:sum(w*C[k] for k,w in parent.interpolate(t,knots))
    def scan(C,dates,ids):
        peak=np.zeros(2);foot=np.zeros((2,3));active={}
        for j in dates:
            t=times[j];X=np.asarray(pos[j])[ids];T=np.asarray(tang[j])[ids];W=Wref[ids]
            G=physical_gram(T,X,coef(C,t));H=W@G@W.swapaxes(1,2)
            m=(H[:,0,0]+H[:,1,1])/2;u=np.hypot((H[:,0,0]-H[:,1,1])/2,(H[:,0,1]+H[:,1,0])/2)
            seg=parent.interpolate(t,knots)[0][0]
            for k,sg in enumerate((-1.,1.)):
                cost=sg*(m-1)+u;i=int(np.argmax(cost));val=float(cost[i]);ii=int(ids[i])
                if val>peak[k]:peak[k]=val;foot[k]=[t,*q[ii]]
                if (seg,k) not in active or val>active[seg,k][0]:
                    v=np.linalg.eigh(H[i])[1][:,k]@W[i];active[seg,k]=(val,j,ii,sg,v)
        return peak,foot,list(active.values())
    whole=np.arange(len(q));alltime=np.arange(len(times));base,feet,cuts=scan(zero,alltime,whole)
    S.update(baseline=base.tolist(),sites=feet.tolist(),baseline_marks=endpoints(zero.astype(np.int64)));save()
    if not S['baseline_marks']['valid']:raise ArithmeticError('rigid-gauge endpoint replay')
    fixed_ids=np.unique(np.r_[whole[::11],[v[2] for v in cuts]])
    fixed_dates=np.unique(np.r_[alltime[::7],[v[1] for v in cuts],[np.argmin(abs(times-t)) for t in knots]])
    hshape=(25,29);hg=reg.Basis(fit.points(hshape),*reg.SH,1);hstate=[];hv=[];diff=[]
    htimes=np.unique(np.r_[knots,ts[::15],ts[[164,315,327]]]);geometry=reg.Basis(fit.points((35,41),.429),*reg.SH,2)
    r=float(arb(rec['bounds']['initial_upper']))/10
    rows=[];rhs=[]
    def add(a,v):rows.append(csr_matrix(a[None]));rhs.append(float(v))
    def put(a,t,v,absolute=False):
        for k,w in parent.interpolate(float(t),knots):
            j=(dim if absolute else 0)+k*block;a[j:j+block]+=w*np.ravel(v)
    for k in range(K):
        for a in range(M):
            for u in range(N):
                i=k*block+a*N+u;m=2*dim+k*M+a
                for sg in (-1,1):
                    row=np.zeros(total);row[i]=sg;row[dim+i]=-1;add(row,0)
                row=np.zeros(total);row[dim+i]=1;row[m]=-1;add(row,0)
        row=np.zeros(total);row[2*dim+k*M:2*dim+(k+1)*M]=1;add(row,TRUST*.995)
    for t in htimes:
        _,P,b,s,L=state(t);F=reg.rational_jets(hg.jets(P),b)@L
        T=F[:,1:3].reshape(*hshape,2,3);x=F[:,0].reshape(*hshape,3)
        h,jac=marked_derivatives(T,x);hstate.append((T,x));hv.append(h);diff.append(jac)
        for c,a,v in geometry_rows(reg.rational_jets(geometry.jets(P),b)@L,r/s):
            row=np.zeros(total);put(row,t,c);put(row,t,a,True);add(row,v)
    probe=np.zeros((M,N));probe[3,4:9]=np.arange(5)/5;probe[8,9:13]=np.arange(4)/4
    T,x=hstate[-1];df=ridge.values(x,probe)[1];E=np.einsum('...a,aij->...ij',df,ridge.PRODUCTS)
    step=2**-15;one=np.eye(3)
    vals=[np.asarray(parent.parent.coordinates(parent.aff.Periods(T@(one+sg*step*E)).H)) for sg in (-1,1)]
    err=float(np.max(abs((vals[1]-vals[0])/(2*step)-np.einsum('iaj,aj->i',diff[-1],probe))))
    if err>3.e-7:raise ArithmeticError(('harmonic directional derivative',err))
    S['marked_derivative_error']=err;save()
    for j,t in enumerate(htimes):
        for k in range(2):
            for sg in (-1,1):
                row=np.zeros(total);put(row,t,sg*diff[j][k]);put(row,0.,-sg*diff[0][k]);row[-1]=-1.
                add(row,-sg*(hv[j][k]-hv[0][k]))
    # Tangent windows are exact at the old movie. The upper quadratic term is
    # dominated by delta*sum |f_j| (a_j dot u)^2 since the absolute frame operator <=delta I.
    low=[(-.12,0.) if k==0 else (-.12,.12) for k in range(K) for _ in range(block)]
    low += [(0,.14)]*(dim+K*M)+[(0.,1.),(0.,2.)]
    heap=[];active=cuts
    for attempt,hw in enumerate((.06,.3,.06,.3,.06,.3)):
        for _,j,i,sg,v in active:
            x=pos[j,i];u=v@tang[j,i];w,_=ridge.basis(x@A.T);c=w*((A@u)**2)[:,None]
            row=np.zeros(total);put(row,times[j],sg*2*c)
            if sg>0:put(row,times[j],TRUST*c,True)
            row[-2]=-1.;add(row,-sg*(u@u-1))
        obj=np.zeros(total);obj[-2:]=[1.,hw];obj[2*dim:2*dim+K*M]=1.e-8
        ans=linprog(obj,A_ub=vstack(rows),b_ub=rhs,bounds=low,method='highs')
        if not ans.success:S['steps'].append(dict(attempt=attempt,message=ans.message));save();continue
        C=np.rint(DEN*ans.x[:dim].reshape(K,M,N)).astype(np.int64)
        if C[0].max()>0 or any(not ridge.directed_trust(c,DEN,arb(14)/100) for c in C):raise ArithmeticError('global positive derivative')
        vv,sites,active=scan(C/DEN,fixed_dates,fixed_ids)
        co=len(controls);controls.append(C);recstep=dict(attempt=attempt,co=co,weight=hw,rough=vv.tolist(),sites=sites.tolist())
        S['steps'].append(recstep);save();heap.append((float(max(vv)),len(S['steps'])-1,C))
    gsites=fit.unique_rows(np.vstack((model.g['BG'].x,fit.points((49,57),.347))));gg=reg.Basis(gsites,*reg.SH,2)
    gt=np.unique(np.r_[view['geometry_times'],knots,(knots[1:]+knots[:-1])/2]);best=float(max(base));seen=set()
    for factor in (1.,.25,.0625,.015625):
        for _,index,initial in sorted(heap,key=lambda z:z[0]):
            C=np.rint(factor*initial).astype(np.int64)
            if C.tobytes() in seen:continue
            seen.add(C.tobytes())
            rr=S['steps'][index]
            if factor!=1:
                controls.append(C);rr=dict(source=index,gain=factor,co=len(controls)-1);S['steps'].append(rr)
            i=index if factor==1 else len(S['steps'])-1
            sub=np.asarray(rr['rough']) if factor==1 else scan(C/DEN,fixed_dates,fixed_ids)[0]
            rr['subset_lower']=float(max(sub));save()
            if max(sub)>=best-1.e-7:continue
            motion=endpoints(C);rr['macro']=motion;save()
            if not motion['valid']:continue
            vv,sites,_=scan(C/DEN,alltime,whole);rr['held']=vv.tolist();rr['held_sites']=sites.tolist();save()
            if max(vv)>=best-1.e-7:continue
            z=np.zeros(3);num=0
            for t in gt:
                _,P,b,s,L=state(t);F=reg.rational_jets(gg.jets(P),b)@L
                z=np.maximum(z,area.contact_price(s*ridge.jets(F,coef(C/DEN,t)),r));num+=1
                if max(z)>=1:break
            rr.update(contacts=z.tolist(),contact_times=num,contact_sites=len(gsites));save()
            if num!=len(gt) or max(z)>=1:continue
            hs=[]
            for t,(T,x) in zip(htimes,hstate):
                d=ridge.values(x,coef(C/DEN,t))[1];J=np.eye(3)+np.einsum('...a,aij->...ij',d,ridge.PRODUCTS)
                hs.append(parent.parent.coordinates(parent.aff.Periods(T@J).H))
            rr['marked_before']=np.ptp(hv,axis=0).tolist();rr['marked_after']=np.ptp(hs,axis=0).tolist()
            rr['squared_initial_scale']=beta/cden
            S['selected']=i;best=float(max(vv))
            np.savez_compressed(o/PAR,coefficients=C,knots=knots,denominator=DEN,axes=ridge.INTEGER_AXES,
                                base_affine_scale=beta,base_affine_coefficients=oldC,base_affine_knots=oldt,
                                base_affine_denominator=cden,target=view['reference_sha'])
            save()
        if S['selected'] is not None:break
    S['finished']=True;save();print('positive nonorthogonal full spatial fields on the actual affine torus',S,flush=True)


if __name__=='__main__':main()
