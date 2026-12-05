"""Repair simultaneous signed focal peaks on the physical spindle after its actual area and material changes."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_move_all_free_horizontal_spindle_sections_to_a_measured_whole_area_level_at_fixed_true_polar_geometry_and_control_all_four_bending_and_spectral_layouts as area
old=area.earlier


def pack(f):
    A=f['acc'];return np.stack((f['X'],f['T'][:,0],f['T'][:,1],A[:,0,0],A[:,0,1],A[:,1,1]))


def physical(W,N,G):
    F,V,am=area.forms(W,N);L=np.linalg.inv(np.linalg.cholesky(G))
    mu,U=np.linalg.eigh(L@F['G']@L.transpose(0,2,1))
    return F,V,(L.transpose(0,2,1)@U),mu-1,am


def combine(fs):
    return [old.merge(old.merge(fs[k],fs[k+2]),fs[k+4]) for k in (0,1)]


def contacts(fs,H,r):
    return np.array([[max(pair[0]) for pair in old.pairs(f,H,r,1)[2]] for f in fs+combine(fs)])


def cluster(fs,rr,H,op,radius):
    cap,cover=old.field.lower_cap_clearance(H,1.49,.723,192,29);tree=cKDTree(cap)
    data=[]
    for k,(f,R) in enumerate(zip(fs,rr)):
        i,j=np.where(abs(f['K'])>min(op['threshold'],max(abs(f['K']).ravel())-.13))
        data.extend((float(abs(f['K'][p,q])),k,int(p),int(q)) for p,q in zip(i,j))
    used=[]
    for _,k,i,j in sorted(data,reverse=True):
        f=fs[k];C=f['X'][i];rad=min(radius,.80*(C[2]-.05),tree.query(C)[0]-cover-.033)
        if rad<.009 or any(np.linalg.norm(C-start)<=r0+rad+.0002 for start,r0,_,_ in used):continue
        e=f['N'][i];v=rr[k][i,:,j]@f['T'][i];v/=np.linalg.norm(v)
        used.append((C,rad,e,v))
        if len(used)>=op['regions']:break
    return used


def group_fields(groups):
    fields=[];owners=[]
    for j,(C,r,e,v) in enumerate(groups):
        w=np.cross(e,v);w/=np.linalg.norm(w);diag=(v+w)/np.sqrt(2)
        for mode,d in ((0,v),(1,v),(1,w),(2,v),(2,w),(2,diag)):
            fields.append(old.field.Field(mode,C,e,d,r,(0,1)));owners.append(j)
    return fields,np.array(owners)


def active(f,X):
    return np.flatnonzero(np.sum((X-f.C)**2,axis=1)<f.r*f.r)


def cert(groups,fields,owners,c):
    # Crude exact global speed bound using |d|<=r, |e| and |v| bounded by their actual dyadic 1-norms.
    rr=[Q(0) for g in groups]
    for i,(F,z) in enumerate(zip(fields,c)):
        if not z:continue
        e=sum(abs(Q(float(v))) for v in F.e);v=sum(abs(Q(float(y))) for y in F.v)
        # max 10 sqrt(t)(1-t)^4 < 2.1.  More tightly, |grad (tangent-linear*cut)| <= (1+2*.8^4)|v|r,
        # |grad ((d·v)^2*cut/2)| <= (1+5)*|v|²r; these bounds do not require unit binary axes.
        cost=(Q(21,10) if F.mode==0 else (Q(2)*v if F.mode==1 else Q(6)*v*v))
        rr[owners[i]]+=abs(Q(float(z)))*Q(float(F.r))*e*cost
    return one-max(rr,default=Q(0))
one=Q(1)


def apply(W,N,fields,owners,c):
    X=W[0];Y=W.copy();nnew=N.copy()
    for j in np.unique(owners):
        slots=np.flatnonzero(owners==j);F=fields[slots[0]];ids=active(F,X)
        if not len(ids):continue
        q=np.zeros(len(ids));g=np.zeros((len(ids),3));h=np.zeros((len(ids),3,3))
        for i in slots:
            if c[i]:
                a,b,d=fields[i].read(X[ids]);q+=c[i]*a;g+=c[i]*b;h+=c[i]*d
        e=F.e
        dq=np.einsum('nid,nd->ni',W[1:3,ids].transpose(1,0,2),g)
        Y[0,ids]+=q[:,None]*e;Y[1,ids]+=dq[:,0,None]*e;Y[2,ids]+=dq[:,1,None]*e
        for p,i,k in ((3,1,1),(4,1,2),(5,2,2)):
            dd=np.sum(W[p,ids]*g,axis=1)+np.einsum('ni,nij,nj->n',W[i,ids],h,W[k,ids])
            Y[p,ids]+=dd[:,None]*e
        m=N[ids]-((N[ids]@e)/(1+g@e))[:,None]*g
        nnew[ids]=m/np.linalg.norm(m,axis=1)[:,None]
    return Y,nnew


def mesh_step(M,fields,owners,co):
    x=M['X'];n=M['N'];sg=np.where(x[:,2]<0,-1.,1.);mirror=np.stack([np.ones_like(sg),np.ones_like(sg),sg],axis=1)
    # The body is the mirror double of its registered upper half, so use the reflected upper-half ambient field at negative heights.
    xx=x*mirror;nn=n*mirror;W=np.zeros((6,len(x),3));W[0]=xx
    Y,N=apply(W,nn,fields,owners,co);return Y[0]*mirror,N*mirror,M['F']


def gradients(L,M,F,V,U,metric,dA,fields):
    n=len(F['X']);m=len(fields);cur=np.zeros((n,2,m));gm=cur.copy();da=np.zeros((3,m));spec=np.zeros((len(M['ratios']),m))
    w=area.weights(L['x'],L['u']);A0=w@np.sqrt(np.linalg.det(L['reference_G']))+HARD
    x=M['X'];sg=np.where(x[:,2]<0,-1.,1.);mirror=np.stack((np.ones_like(sg),np.ones_like(sg),sg),axis=1)
    xx=x*mirror;_,pl_der=area.pl(x,M['F'],True)
    for j,f in enumerate(fields):
        ids=active(f,F['X']);mi=active(f,xx)
        if len(ids):
            _,g,h=f.read(F['X'][ids]);T=F['T'][ids];N=F['N'][ids];ne=N@f.e;ng=np.sum(N*g,axis=1)
            for k in range(2):
                t=np.einsum('ni,nid->nd',V[ids,:,k],T);v=np.einsum('ni,nid->nd',U[ids,:,k],T)
                kg=F['K'][ids,k]
                cur[ids,k,j]=ne*(kg*ng-np.einsum('ni,nij,nj->n',t,h,t))-2*kg*(t@f.e)*np.sum(t*g,axis=1)
                gm[ids,k,j]=2*(v@f.e)*np.sum(v*g,axis=1)
            da[:2,j]=w[:,ids]@(dA[ids]*(g@f.e-ne*ng))/A0
        if len(mi):
            val=f.read(xx[mi],0)[0];disp=val[:,None]*f.e*mirror[mi]
            da[2,j]=np.sum(pl_der[mi]*disp)/L['pl_reference'];spec[:,j]=np.einsum('knd,nd->k',M['loads'][:,mi],disp)
    return cur,gm,da,spec


HARD=.330810794+2*np.pi*1.49**2*(1-np.cos(.723))


def measured(D,M,ds):
    rules=area.weights(D['x'],D['u'])
    return np.r_[(rules@ds+HARD)/(rules@np.sqrt(np.linalg.det(D['reference_G']))+HARD)-1,
                 area.pl(M['X'],M['F'])/D['pl_reference']-1]


def model(D,Ms,frames,fields,op,grp,j,it,out):
    F,R,U,gm,ds=zip(*frames);n=len(fields);A=[];b=[];all_da=[]
    B=max(abs(f['K']).max() for f in F)
    def add(a,v,t=0):
        a=np.atleast_2d(a);A.append(np.column_stack((a,np.full(len(a),t))));b.extend(np.broadcast_to(v,len(a)))
    for d,M,f,r,v,mu,am in zip(D,Ms,F,R,U,gm,ds):
        kg,gr,da,sp=gradients(d,M,f,r,v,mu,am,fields);all_da.append(da);k=f['K']
        ids,jj=np.where(abs(k)>B-.15);add(np.sign(k[ids,jj,None])*kg[ids,jj],B-abs(k[ids,jj]),1)
        old=abs(k).max()
        ids,jj=np.where(abs(k)>old-.12);add(np.sign(k[ids,jj,None])*kg[ids,jj],max(old,1/op['r'])+.0008-abs(k[ids,jj]))
        a,g=np.where(abs(mu)>abs(mu).max()-.095)
        add(np.sign(mu[a,g,None])*gr[a,g],abs(mu).max()+.00035-abs(mu[a,g]))
        ar=measured(d,M,am);cap=abs(ar)+.000015
        add(da,cap-ar);add(-da,cap+ar);add(sp,M['ratios'].max()+.00009-M['ratios'])
    # Keep the primary two fine registered area errors in their present common direction.
    for idx in (1,5):
        ar=measured(D[idx],Ms[idx],ds[idx]);f=F[idx]
        da=all_da[idx]
        if abs(ar[1])>5e-5:add(np.sign(ar[1])*da[1],0.)
    A=np.vstack(A);b=np.array(b);res=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,
        bounds=[(-op['bound'],op['bound'])]*n+[(0,.28)],method='highs-ds')
    np.savez_compressed(out/f'focal-peak-model-{j}-{it}-{grp}.npz',A=A,b=b,coeff=res.x if res.success else [],status=res.message)
    if not res.success or res.x[-1]<1e-6:return None
    target=.88*res.x[-1]
    small=np.column_stack((A[:,:-1],np.zeros(len(A))))
    coupling=np.vstack((np.eye(n),-np.eye(n)))
    rows=np.vstack((small,np.column_stack((coupling,-np.ones(2*n)))))
    rhs=np.r_[b-A[:,-1]*target,np.zeros(2*n)]
    short=linprog(np.r_[np.zeros(n),1.],A_ub=rows,b_ub=rhs,
        bounds=[(-op['bound'],op['bound'])]*n+[(0,op['bound'])],method='highs-ds')
    proposal=short.x[:n] if short.success else res.x[:n]
    np.savez_compressed(out/f'focal-peak-short-direction-{j}-{it}-{grp}.npz',coeff=proposal,target=target,success=short.success)
    return proposal


def separated(groups):
    for i,(center,r,_,_) in enumerate(groups):
        for other,s,_,_ in groups[:i]:
            if sum((Q(float(a))-Q(float(b)))**2 for a,b in zip(center,other))<=(Q(float(r))+Q(float(s)))**2:
                raise ArithmeticError('The compact support balls intersect')
    return True


def main(cfg,src,out):
    op=cfg['focal_area'];beg=time.perf_counter();history=[]
    def emit(tag,**kw):
        d=dict(tag=tag,seconds=time.perf_counter()-beg,**kw);history.append(d)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False))
        print('REGISTERED_MULTIPLE_FOCAL',tag,json.dumps(d,allow_nan=False),flush=True)
    for j in op['times']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=(hard['X'],hard['N'])
        if H[0][:192*29,2].max()>=.049:raise ValueError('The shape support could enter the lower donor')
        D=[];Ms=[];frames=[];fixed=[]
        for k in range(6):
            ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz')
            fixed.append(dict(lower=ref['CR'],upper=ref['P1']))
            if k<4:
                d=area.read(src,f'whole-area-physical-world-{j}-{k}.npz')
                M=area.read(src,f'whole-area-physical-mesh-{j}-{k}.npz')
            else:
                d=area.read(src,f'actual-material-pullback-{j}-0-{k%2}.npz')
                if not all(np.array_equal(d[key],D[k%2][key]) for key in ('x','u')) or np.max(abs(d['reference_G']-D[k%2]['reference_G']))>1e-12:
                    raise ValueError('Source samples differ in their material parameters or initial metric')
            d['pl_reference']=area.pl(ref['X'],ref['F'])
            P=physical(d['W'],d['N'],d['reference_G'])
            if np.max(abs(P[0]['G']-d['G']))>2e-8 or np.max(abs(P[0]['II']-d['II']))>2e-8:
                raise ValueError('Saved complete six-jet and signed forms disagree')
            if k>=4:
                orient=old.orientation(frames[k%2][0])*old.orientation(P[0])
                if orient<0:P=physical(d['W'],-d['N'],d['reference_G'])
                d.update({s:P[0][s] for s in ('G','II','K','N')})
                waist=int(np.sum(abs(Ms[k%2]['X'][:,2])<1e-13))
                if not waist or 192%waist:raise ArithmeticError('Missing closed waist resolution')
                X,N,F,meta=old.middle.spectra.surface.build(d,hard,192,29,192//waist)
                M=old.middle.shape_mesh(X,N,F,fixed[k],op['load_count'])
            D.append(d);Ms.append(M);frames.append(P)
        for it in range(op['steps']):
            FF=[f[0] for f in frames];rays=[f[1] for f in frames]
            B=np.array([abs(f['K']).max() for f in FF]);G=np.array([abs(f[3]).max() for f in frames])
            A=np.array([measured(d,m,p[4]) for d,m,p in zip(D,Ms,frames)])
            S=np.array([m['ratios'].max() for m in Ms]);ball0=contacts(FF,H,op['r']);accepted=False
            emit('baseline',index=j,iteration=it,peak=B.tolist(),area=A.tolist(),gram=G.tolist(),signed_ball=ball0.tolist(),spectrum=S.tolist(),extrema=old.extrema(FF,D))
            for grp,radius in enumerate(op['radii']):
                groups=cluster(FF,rays,H,op,radius)
                if not groups:continue
                separated(groups);fields,owners=group_fields(groups)
                c=model(D,Ms,frames,fields,op,grp,j,it,out)
                if c is None:
                    emit('empty_direction',index=j,iteration=it,radius=radius);continue
                for alpha in (1.,.65,.36,.16,.07,.025):
                    co=alpha*c;speed=cert(groups,fields,owners,co)
                    if speed<=0:continue
                    wns=[apply(d['W'],f['N'],fields,owners,co) for d,f in zip(D,FF)]
                    trial=[physical(w,n,d['reference_G']) for (w,n),d in zip(wns,D)]
                    pp=np.array([abs(f[0]['K']).max() for f in trial]);gg=np.array([abs(f[3]).max() for f in trial])
                    pts=[mesh_step(m,fields,owners,co) for m in Ms]
                    ar=np.array([measured(d,dict(X=p[0],F=p[2]),f[4]) for d,p,f in zip(D,pts,trial)])
                    ok=(pp.max()<B.max()-.0001 and np.all(pp<=np.maximum(B,1/op['r'])+.0015) and np.all(gg<=G+.0007)
                          and np.all(abs(ar)<=abs(A)+.000035) and abs(ar[[1,5],1]).mean()<=abs(A[[1,5],1]).mean()+.000015)
                    bb=None;ss=None
                    if ok:
                        bb=contacts([f[0] for f in trial],H,op['r']);ok=np.all(bb<=np.maximum(0,ball0+1.5e-7))
                    if ok:
                        new_m=old.middle.systems(pts,fixed,op['load_count']);ss=np.array([m['ratios'].max() for m in new_m])
                        ok=np.all(ss<=S+.0002) and ss.max()<=S.max()+.0001
                    emit('trial',index=j,iteration=it,radius=radius,alpha=alpha,peak=pp.tolist(),gram=gg.tolist(),area=ar.tolist(),
                            lower_speed=float(speed),ball=None if bb is None else bb.tolist(),spectrum=None if ss is None else ss.tolist(),accepted=bool(ok))
                    if not ok:continue
                    np.savez_compressed(out/f'accepted-physical-focal-{j}-{it}.npz',center=np.stack([v.C for v in fields]),
                        radius=[v.r for v in fields],direction=np.stack([v.e for v in fields]),tangent=np.stack([v.v for v in fields]),mode=[v.mode for v in fields],
                        owner=owners,coeff=co,lower_speed=str(speed),index=j,time=cfg['shared_read']['times'][j])
                    for k,(d,p,(w,n),m) in enumerate(zip(D,trial,wns,new_m)):
                        d.update(W=w,**{s:p[0][s] for s in ('N','II','G','K')})
                        np.savez_compressed(out/f'physical-focal-world-{j}-{it}-{k}.npz',**{key:v for key,v in d.items() if key!='pl_reference'})
                        np.savez_compressed(out/f'physical-focal-mesh-{j}-{it}-{k}.npz',**m)
                    frames=trial;Ms=new_m;accepted=True
                    break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-physical-*.npz'))])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
