"""Reduce the complete cap's angular-clock strain over all piecewise linear tangent fields."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

from joined_material import member
from normal_world import maps, evaluate
from plane_world import Seat, transport_maps, current
from ray_world import scalar_jets, world, true_ray_six, dot, R, PAIRS
from geodesic_step import Changed


def read(inp,cfg,key,name):
    with np.load(member(inp/str(cfg[key]),name),allow_pickle=False) as f:
        return {k:f[k].copy() for k in f}


def regular_pole(inp,cfg,A,Xnear,Nnear):
    raw=read(inp,cfg,'parent_archive',cfg['parent_member'])
    W=Changed(raw)
    # Powers z^n b_n(|z|^2), with the actual spline coefficients. The other
    # old radial B-spline controls vanish through order two at the origin.
    C=W.C[:,:3]
    b=C.sum(axis=0).copy();bp=-sum(j*C[j] for j in range(1,5))
    b+=np.einsum('i,nid->nd',W.sp(0.)[:-3],W.cs[:3])
    bp+=np.einsum('i,nid->nd',W.sp(0.,1)[:-3],W.cs[:3])
    jets=np.stack([b[0].real,b[1].real,-b[1].imag,
                   2*(bp[0]+b[2]).real,-2*b[2].imag,2*(bp[0]-b[2]).real])
    z=read(inp,cfg,'twenty_steps','actual-whole-quartic-polar-world-with-free-polar-jet-and-contact-coefficients.npz')
    transverse=read(inp,cfg,'transverse_archive','actual-spd-transverse-coefficients-on-the-twentieth-whole-world.npz')
    nc=len(z['coefficients']); ix=nc-len(z['sites'])-6
    # The polar cutoff is (1-r^2/.49^2)^4. The 6 exact scalar modes are
    # 1, x, z, x^2-z^2, 2xz, x^2+z^2 times that cutoff.
    H=np.zeros((6,nc));H[0,ix]=1.;H[1,ix+1]=1.;H[2,ix+2]=1.
    H[3,ix]=H[5,ix]=-8/.49**2
    H[3,ix+3]=2.;H[5,ix+3]=-2.;H[4,ix+4]=2.;H[3,ix+5]=H[5,ix+5]=2.
    jets+=H@z['coefficients'];psi=H@transverse['coefficients']
    Y=jets*A
    q=jets.copy()+psi[0]*Y
    q[1:3]+=psi[1:3,None]*Y[0]
    for k,(i,j) in enumerate(PAIRS):
        q[k+3]+=psi[i+1]*Y[j+1]+psi[j+1]*Y[i+1]+psi[k+3]*Y[0]
    X=q[:1].copy(); tang=q[1:3]; n=np.cross(*tang);n/=np.linalg.norm(n)
    if n@Nnear<0:n=-n
    t=tang[0]/np.linalg.norm(tang[0]);fr=np.stack((t,np.cross(n,t)));E=fr@tang.T
    Bi=-np.array([[q[3]@n,q[4]@n],[q[4]@n,q[5]@n]])
    inv=np.linalg.inv(E);B=inv.T@Bi@inv
    d=dict(X=X,N=n[None,:],T=fr[0,None,:],Z=fr[1,None,:],frame=fr[None,:,:],
           B=B[None,:,:],E=E[None,:,:],theta=np.zeros(1),depth=np.full(1,100.))
    sl=[slice(0,1)]
    h=read(inp,cfg,'normal_archive','actual-normal-sphere-field-and-complete-parent-provenance.npz')
    normal=evaluate(d,maps(d,list(zip(h['centers'],h['angular_width']))),h['coeff'],sl,A)
    d.update(X=normal['X'],B=normal['B'],E=normal['E'])
    seat=Seat(inp,2*np.pi*raw['arc_constants'][1]); hh=read(inp,cfg,'plane_archive',
                          'actual-tangent-plane-support-field-on-the-thirty-eighth-world.npz')
    modes=[(u,w,int(k),h,H) for u,(w,k,h,H) in zip(hh['centers'],hh['parameters'])]
    plane=current(d,transport_maps(d,seat.evaluate(d),modes),hh['coefficients'],sl,A)
    d.update(X=plane['X'],B=plane['B'],E=plane['E'],target=np.eye(2)[None,:,:])
    sp=read(inp,cfg,'spatial_archive','actual-spatial-ball-corrections-to-the-forty-third-world.npz')
    b=world(d,A,scalar_jets(d,sp['centers'],sp['widths'],sp['axes']),sp['coefficients'])
    v=b['P'][0];n=b['N'][0]
    if np.linalg.norm(v-Xnear)>4e-3 or n@Nnear<.998:
        raise ArithmeticError(('independent polar center and innermost ring',v,Xnear,n@Nnear))
    ff=b['F'][0];te=ff[0]/np.linalg.norm(ff[0]);frame=np.stack((te,np.cross(n,te)))
    inv=np.linalg.inv(frame@ff.T);B=inv.T@b['shape'][0]@inv
    print('ACTUAL_CARTESIAN_POLE_FROM_FOURIER_AND_ALL_ACCEPTED_POLAR_CONTROLS',
          v,n,np.linalg.eigvalsh(B),np.linalg.norm(v-Xnear),n@Nnear,flush=True)
    return v,n,frame,B


def full_data(inp,cfg):
    z=read(inp,cfg,'spatial_archive','actual-single-sphere-flow-section-and-physical-second-jets.npz')
    W=z['world_six'];N=z['outward'];A=z['actual_support_diagonal']
    T=W[:,1]/np.linalg.norm(W[:,1],axis=1)[:,None];Z=np.cross(N,T)
    fr=np.stack((T,Z),axis=1);E0=fr@W[:,1:3].swapaxes(1,2)
    inv=np.linalg.inv(E0)
    b=-np.einsum('ni,nji->nj',N,W[:,[3,4,4,5]]).reshape(-1,2,2)
    B=inv.swapaxes(1,2)@b@inv;E=E0@z['old_to_sphere']
    ei=np.linalg.inv(E);H=ei.swapaxes(1,2)@z['parent_target_in_material']@ei
    X=W[:,0];ends=z['original_ring_ends'];starts=np.r_[0,ends[:-1]]
    last=int(np.argmax(z['material_depth']))
    p,n,fram,b=regular_pole(inp,cfg,A,X[last],N[last])
    d=dict(X=np.vstack((X,p)),N=np.vstack((N,n)),frame=np.concatenate((fr,fram[None])),
           B=np.concatenate((B,b[None])),target=np.concatenate((H,np.eye(2)[None])),
           depth=np.r_[z['material_depth'],z['material_depth'][last]+1e-4],
           theta=np.r_[z['material_angle'],0.])
    return d,A,E,starts,ends


def topology(d,starts,ends,nangle,stride):
    # Use actual uniform-angle material rings only. The off-grid check rings
    # remain in the independent all-station geometry check. A regular
    # Cartesian pole obtained from the original coefficients closes the fan.
    selected=[];last=-np.inf
    for s,e in zip(starts,ends):
        if e-s!=256:continue
        t=d['depth'][s]
        if t-last<1e-5:continue
        selected.append(int(s));last=t
    selected=selected[::stride] if stride>1 else selected
    smax=[int(s) for s,e in zip(starts,ends) if e-s==256][-1]
    if abs(d['depth'][selected[-1]]-d['depth'][smax])>1e-5:selected.append(smax)
    ids=np.concatenate([s+np.arange(nangle)*(256//nangle) for s in selected])
    ids=np.r_[ids,len(d['X'])-1];p=len(ids)-1
    lo=np.arange((len(selected)-1)*nangle);j=(lo//nangle)*nangle+(lo+1)%nangle
    k=lo+nangle;l=j+nangle
    tri=np.vstack((np.c_[lo,j,l],np.c_[lo,l,k],
                   np.c_[p-nangle+np.arange(nangle),p-nangle+(np.arange(nangle)+1)%nangle,
                         np.full(nangle,p)])).astype(int)
    return ids,tri,nangle


def membrane(X,tri,V=None):
    L=X[tri[:,1:]]-X[tri[:,:1]]
    G=L@L.swapaxes(1,2);inv=np.linalg.inv(G);area=np.linalg.norm(np.cross(L[:,0],L[:,1]),axis=1)/2
    if area.min()<=0:raise ArithmeticError('zero triangle in material mesh')
    if V is None:return L,G,area
    M=V[tri[:,1:]]-V[tri[:,:1]]
    mixed=L@M.swapaxes(1,2);e=(mixed+mixed.swapaxes(1,2))/2
    B=inv@e@inv
    square=np.sum(e*B,axis=(1,2))
    E=.5*np.sum(area*square)
    C=-B@e@inv+.25*square[:,None,None]*inv
    gL=area[:,None,None]*(B@M+2*C@L)
    gM=area[:,None,None]*(B@L)
    def scatter(Q):
        w=np.zeros_like(X)
        np.add.at(w,tri[:,0],-Q[:,0]-Q[:,1]);np.add.at(w,tri[:,1],Q[:,0]);np.add.at(w,tri[:,2],Q[:,1])
        return w
    return E,scatter(gL),scatter(gM),np.sqrt(np.maximum(square,0)),area


def solve_clock(X,N,top,rim_velocity):
    ids,tri,nb=top;x=X[ids];n=N[ids]
    axis=np.eye(3)[np.argmin(abs(n),axis=1)]
    t=np.cross(n,axis);t/=np.linalg.norm(t,axis=1)[:,None]
    fr=np.stack((t,np.cross(n,t)),axis=1)
    L,G,area=membrane(x,tri)
    chol=np.linalg.inv(np.linalg.cholesky(G));E=chol@L
    # Each face has the three orthonormal strain components xx, xy*sqrt2, yy.
    rr=[];cc=[];vv=[];r0=3*np.arange(len(tri))
    for h,(a,b) in enumerate(((-1,-1),(1,0),(0,1))):
        grad=chol@np.array([a,b],float)
        for k in range(2):
            w=fr[tri[:,h],k];proj=np.einsum('ni,nji->nj',w,E)
            block=np.stack((proj[:,0]*grad[:,0],(proj[:,0]*grad[:,1]+proj[:,1]*grad[:,0])/2**.5,
                            proj[:,1]*grad[:,1]),axis=1)*np.sqrt(area)[:,None]
            rr.append((r0[:,None]+np.arange(3)).ravel());cc.append(np.repeat(2*tri[:,h]+k,3));vv.append(block.ravel())
    S=sparse.csr_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
                        shape=(3*len(tri),2*len(x)))
    v0=np.einsum('ni,nji->nj',rim_velocity,fr[:nb]).ravel()
    if np.max(abs(dot(rim_velocity,n[:nb])))>3e-9:raise ArithmeticError('prescribed clock has normal part')
    F=S[:,2*nb:];rhs=-(S[:,:2*nb]@v0);K=(F.T@F).tocsc()
    # Column equilibration leaves the finite minimizer unchanged.
    diag=np.sqrt(K.diagonal());D=sparse.diags(1/diag)
    v=spsolve((D@K@D).tocsc(),(F.T@rhs)/diag)/diag
    vec=np.r_[v0,v];V=np.einsum('ni,nij->nj',vec.reshape(-1,2),fr)
    u=S@vec;optimal=float(np.linalg.norm(F.T@u,ord=np.inf)/max(1.,np.linalg.norm(F.T@rhs,ord=np.inf)))
    E,gX,gV,res,area=membrane(x,tri,V);lsq=float(u@u)/2
    if abs(lsq-E)>2e-8*max(1.,E) or optimal>2e-8:raise ArithmeticError(('whole Korn solve',E,lsq,optimal))
    print('COMPLETE_CAP_KORN_MINIMUM_WITH_LITERAL_OPEN_WAIST_CLOCK',nb,len(ids),len(tri),
          json.dumps(dict(hemisphere_energy=E,area=float(area.sum()),rms=float(np.sqrt(2*E/area.sum())),
                peak_face_strain=float(res.max()),p95=float(np.quantile(res,.95)),
                optimality=optimal,min_triangle_area=float(area.min()))),flush=True)
    return E,gX,gV,V,fr,optimal


def get_load(d,A,S,b,top,clock):
    ids=top[0];E,gX,gV,V=clock[:4]
    n=b['N'][ids];ax=b['P'][ids]*A; gn=dot(gV,n)
    w0=dot(gX,ax)+gn*dot(V,n*A)
    cov=np.einsum('nij,nj->ni',b['F'][ids],V)
    grad=np.linalg.solve(b['G'][ids],cov[:,:,None])[:,:,0]
    w12=(gn*dot(n,ax))[:,None]*grad
    pressure=(S[0][ids].T@w0+S[1][ids].T@w12[:,0]+S[2][ids].T@w12[:,1])
    return np.asarray(pressure),np.column_stack((w0,w12))


def transported_upper(b,top,previous):
    ids,tri,_=top;v=previous[3];n=b['N'][ids]
    transported=v-dot(v,n)[:,None]*n
    return membrane(b['P'][ids],tri,transported)[0]


def direction(d,A,M,b,loads,energies,extra):
    m=M[0].shape[1];rows=[];rhs=[]
    def cut(g,h,epi=0.):
        rows.append(np.r_[g,-g,epi]);rhs.append(h)
    for g,E in zip(loads,energies):cut(g/E,0.,-1.)
    def jet(i,c):return sum(co*m0.getrow(i).toarray().ravel() for co,m0 in zip(c,M))
    foc=b['f'].max(1);peak=foc.max()
    # The accumulated objective is clock energy. Keep the actual focal
    # maximum under its preexisting value, including both principal signs.
    from normal_world import select
    for i in extra|set(select(foc,d,peak,.05,210)):
        for a in (0,1):
            t=b['kv'][i,:,a];x,y=t;T=t@b['F'][i];k=b['k'][i,a];n=b['N'][i]
            sec=x*x*b['sec'][i,0]+2*x*y*b['sec'][i,1]+y*y*b['sec'][i,2]
            gamma=np.linalg.solve(b['G'][i],b['F'][i]@sec)
            Y=b['P'][i]*A;nu=n@Y;na=n@(A*T)
            g=np.r_[k*(n@(A*n)-2*T@(A*T)),nu*gamma-2*t*(na+k*T@Y),
                    -nu*x*x,-2*nu*x*y,-nu*y*y]
            cut(R*np.sign(k)*jet(i,g),peak-R*abs(k)+2e-8)
    for i in select(b['diam'],d,b['diam'].max(),.2,44):
        z=b['P'][i];fac=2*(z@(z*A))/np.linalg.norm(z)
        cut(fac*M[0].getrow(i).toarray().ravel(),9.549-b['diam'][i])
    from scipy.optimize import linprog
    sol=linprog(np.r_[np.full(2*m,.000008),1.],A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
                bounds=[(0,.10)]*(2*m)+[(None,None)],method='highs')
    return (sol.x[:m]-sol.x[m:2*m],sol.x[-1]) if sol.success else (None,sol.message)


def save_fields(out,solutions,tops,loads):
    for j,(state,top,w) in enumerate(zip(solutions,tops,loads)):
        E,gX,gV,V,_,optimal=state;ids,tri,nb=top
        np.savez_compressed(out/f'actual-area-weighted-whole-cap-killing-clock-and-world-load-{j}.npz',
                           energy=E,velocity=V,world_position_load=gX,tangent_field_load=gV,
                           scalar_and_grad_load=w,material_ids=ids,faces=tri,rim_count=nb,
                           optimality=optimal)


def run():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    d,A,material,starts,ends=full_data(inp,cfg)
    sp=read(inp,cfg,'spatial_archive','actual-spatial-ball-corrections-to-the-forty-third-world.npz')
    S=scalar_jets(d,sp['centers'],sp['widths'],sp['axes'])
    coeff=np.zeros(len(sp['coefficients']));b=world(d,A,S,coeff)
    target_focal=1.080771458401465
    if abs(b['f'][:-1].max()-target_focal)>3e-7:
        raise ArithmeticError(('restored world with regular pole',b['vals'],target_focal))
    if max(np.max(abs(m[starts[0]:ends[0]].data),initial=0) for m in S)>0:
        raise ArithmeticError('prescribed rim moved')
    tops=[topology(d,starts,ends,n,st) for n,st in ((128,2),(256,1))]
    rim=[]
    for ids,_,nb in tops:
        # At depth zero the entire original circle is the actual convex waist
        # in unit arc parametrization. Its derivative in angle has length R0.
        ii=ids[:nb];t=np.einsum('ni,nij->nj',material[ii,:,0],d['frame'][ii])
        if np.ptp(np.linalg.norm(t,axis=1))>2e-10:raise ArithmeticError('waist arc speed')
        rim.append(t/np.linalg.norm(t,axis=1)[:,None])
    hist=[];extra=set();first=True
    for stage in range(cfg['iterations']+1):
        clocks=[solve_clock(b['P'],b['N'],top,v) for top,v in zip(tops,rim)]
        raw=[get_load(d,A,S,b,top,clock) for top,clock in zip(tops,clocks)]
        energies=np.array([k[0] for k in clocks]);loads=[g[0] for g in raw]
        save_fields(out,clocks,tops,[g[1] for g in raw])
        np.savez_compressed(out/'actual-whole-sphere-killing-reduction-world-state.npz',
                            coeff=coeff,energies=energies,geometry=b['vals'],
                            centers=sp['centers'],widths=sp['widths'],axes=sp['axes'])
        if first:
            k=int(np.argmax(abs(loads[0])+abs(loads[1])));v=np.zeros(len(coeff));v[k]=1.;eps=1e-5
            hi=world(d,A,S,coeff+eps*v);lo=world(d,A,S,coeff-eps*v)
            for j,(top,cl) in enumerate(zip(tops,clocks)):
                fd=(transported_upper(hi,top,cl)-transported_upper(lo,top,cl))/(2*eps)
                rel=abs(fd-loads[j][k])/max(1.,abs(fd),abs(loads[j][k]))
                print('TRUE_WORLD_AND_MOVING_TANGENT_PLANE_KORN_ENVELOPE_DIFFERENCE',j,k,
                      fd,loads[j][k],rel,flush=True)
                if rel>1e-5:raise ArithmeticError('Korn world adjoint')
            del hi,lo;first=False
        if stage==cfg['iterations']:break
        accepted=False
        for exch in range(8):
            step,eta=direction(d,A,S,b,loads,energies,extra)
            if step is None or eta>=-1e-9:
                print('WHOLE_CLOCK_CONE_STATUS',stage,exch,eta,flush=True);break
            bad=None
            for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
                trial=world(d,A,S,coeff+scale*step)
                if trial is None:continue
                vals=trial['vals']
                if bad is None:bad=trial['f'].max(1)
                if vals[1]>b['vals'][1]+2e-8 or vals[2]>=9.55 or vals[3]<=.04:continue
                upper=np.array([transported_upper(trial,top,cl) for top,cl in zip(tops,clocks)])
                if np.all(upper<energies*(1-1e-7)):
                    coeff+=scale*step;b=trial;record=dict(step=stage+1,scale=scale,
                        old=energies.tolist(),projected_test_upper=upper.tolist(),physical_values=vals.tolist())
                    hist.append(record);print('ACCEPTED_REAL_SPATIAL_WORLD_BY_BOTH_COMPLETE_CLOCKS',
                                               json.dumps(record),flush=True)
                    np.savez_compressed(out/'last-accepted-physical-korn-coefficients.npz',coeff=coeff)
                    accepted=True;break
            if accepted:break
            if bad is None:break
            prev=len(extra);extra.update(np.argsort(bad)[-40:].tolist())
            from normal_world import select
            extra.update(select(bad,d,bad.max(),.035,85))
            print('WHOLE_CLOCK_GEOMETRIC_EXCHANGE',exch,len(extra)-prev,flush=True)
            if len(extra)==prev:break
        if not accepted:break
    (out/'whole-cap-killing-clock-world-history.json').write_text(json.dumps(hist)+'\n')


if __name__=='__main__':run()
