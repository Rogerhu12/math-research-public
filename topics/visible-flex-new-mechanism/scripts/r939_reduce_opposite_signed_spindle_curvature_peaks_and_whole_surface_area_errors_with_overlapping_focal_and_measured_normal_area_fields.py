"""Change both the actual whole spindle area and the largest signed focal value on the late registered frames."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as core
old,area=core.old,core.area
physical,measured=core.physical,core.measured
apply,cert,gradients,mesh_step,contacts=core.apply,core.cert,core.gradients,core.mesh_step,core.contacts


def area_directions(layout,frame,H,radius,number):
    # Rank broad normal displacements using the first variation of total physical area.
    X=frame['X'];N=frame['N'];cap,cover=old.field.lower_cap_clearance(H,1.49,.723,192,29)
    hard=cKDTree(cap);tree=cKDTree(X)
    stride=max(1,len(X)//640);sample=np.arange(0,len(X),stride)
    mass=area.weights(layout['x'],layout['u'])[0]*np.sqrt(np.linalg.det(frame['G']))
    clearance=hard.query(X[sample])[0]-cover-.035
    ranked=[]
    for j,rc in zip(sample,clearance):
        rad=min(float(radius),.75*(X[j,2]-.05),float(rc))
        if rad<.14:continue
        ids=np.asarray(tree.query_ball_point(X[j],rad),dtype=int)
        if len(ids)<8:continue
        c=X[j];e=N[j];d=X[ids]-c;u=np.einsum('nd,nd->n',d,d)/rad**2
        grad=(-10*np.maximum(0,1-u)**4)[:,None]*d
        trace=grad@e-(N[ids]@e)*np.sum(grad*N[ids],axis=1)
        score=abs(mass[ids]@trace)
        t=frame['T'][j,0];t=t/np.linalg.norm(t);ranked.append((float(score),j,c,rad,e,t))
    groups=[]
    for score,j,c,r,e,t in sorted(ranked,key=lambda v:(-v[0],v[1])):
        if score<=0 or any(np.linalg.norm(c-a)<.9*min(r,b) for a,b,_,_ in groups):continue
        groups.append((c,r,e,t))
        if len(groups)>=number:break
    return groups


def ordered_rows(frames,H,r,count,fields):
    result=[]
    for f in frames+core.combine(frames):
        x,n,sides=old.pairs(f,H,r,count);mirror=np.array([1.,1.,-1.])
        X=np.vstack((x,x*mirror));N=np.vstack((n,n*mirror))
        for loss,i,j,sign,ray in sides:
            topi=np.where((i<len(x))[:,None],1.,mirror[None,:]);topj=np.where((j<len(x))[:,None],1.,mirror[None,:])
            xi=X[i]*topi;xj=X[j]*topj;ni=N[i]*topi;row=np.zeros((len(i),len(fields)))
            for k,F in enumerate(fields):
                si,g=F.read(xi,1);sj=F.read(xj,0)[0]
                ne=ni@F.e;gn=np.sum(g*ni,axis=1)
                dn=-ne[:,None]*(g-gn[:,None]*ni)
                velocity=(si[:,None]*F.e+sign*r*dn)*topi-sj[:,None]*F.e*topj
                row[:,k]=-np.sum(ray*velocity,axis=1)
            result.append((loss,row))
    return result


def model(D,Ms,frames,fields,op,H,grp,j,it,out):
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
    for idx in (1,3,5):
        ar=measured(D[idx],Ms[idx],ds[idx]);f=F[idx]
        da=all_da[idx]
        if abs(ar[1])>5e-5:add(np.sign(ar[1])*da[1],0.,op['area_per_curvature'])
    for gap,dr in ordered_rows(list(F),H,op['r'],op['ball_rows'],fields):
        limit=max(0.,float(gap.max())-op['ball_decrease'])
        add(dr,limit-gap)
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


def main(cfg,src,out):
    op=cfg['focal_area'];beg=time.perf_counter();history=[]
    def emit(tag,**kw):
        d=dict(tag=tag,seconds=time.perf_counter()-beg,**kw);history.append(d)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False))
        print('REGISTERED_LATE_AREA_AND_FOCUS',tag,json.dumps(d,allow_nan=False),flush=True)
    emit('overlap_jet_audit',six_trace_difference=core.check_intersecting_jets())
    for j in op['times']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=(hard['X'],hard['N'])
        if H[0][:192*29,2].max()>=.049:raise ValueError('The shape support could enter the lower donor')
        D=[];Ms=[];frames=[];fixed=[]
        for k in range(6):
            ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz')
            fixed.append(dict(lower=ref['CR'],upper=ref['P1']))
            if k<4:
                d=area.read(src,f'late-source-world-{j}-{k}.npz');M=area.read(src,f'late-source-mesh-{j}-{k}.npz')
            else:
                d=area.read(src,f'late-extra-world-{j}-{k%2}.npz')
                if any(not np.array_equal(d[key],D[k%2][key]) for key in ('x','u')) or np.max(abs(d['reference_G']-D[k%2]['reference_G']))>1e-12:raise ArithmeticError('Different material nodes or initial reference')
            d['pl_reference']=area.pl(ref['X'],ref['F'])
            P=physical(d['W'],d['N'],d['reference_G'])
            if np.max(abs(P[0]['G']-d['G']))>2e-8 or np.max(abs(P[0]['II']-d['II']))>2e-8:raise ValueError('Saved physical forms disagree')
            if k>=4:
                if old.orientation(frames[k%2][0])*old.orientation(P[0])<0:P=physical(d['W'],-d['N'],d['reference_G'])
                d.update({key:P[0][key] for key in ('G','II','K','N')})
                waist=int(np.sum(abs(Ms[k%2]['X'][:,2])<1e-13))
                if not waist or 192%waist:raise ArithmeticError('Unresolved mesh waist')
                X,N,F,meta=old.middle.spectra.surface.build(d,hard,192,29,192//waist);M=old.middle.shape_mesh(X,N,F,fixed[k],op['load_count'])
            D.append(d);Ms.append(M);frames.append(P)
        for it in range(op['steps']):
            FF=[f[0] for f in frames];rays=[f[1] for f in frames]
            B=np.array([abs(f['K']).max() for f in FF]);G=np.array([abs(f[3]).max() for f in frames])
            A=np.array([measured(d,m,p[4]) for d,m,p in zip(D,Ms,frames)])
            S=np.array([m['ratios'].max() for m in Ms]);ball0=contacts(FF,H,op['r']);accepted=False
            emit('baseline',index=j,iteration=it,peak=B.tolist(),area=A.tolist(),gram=G.tolist(),signed_ball=ball0.tolist(),spectrum=S.tolist(),extrema=old.extrema(FF,D))
            for grp,radius in enumerate(op['radii']):
                groups=core.cluster(FF,rays,H,op,radius)
                if not groups:continue
                charge=area_directions(D[5],FF[5],H,op['area_radius'],op['broad_regions'])
                if not charge:continue
                groups+=charge
                fields,owners=core.group_fields(groups)
                c=model(D,Ms,frames,fields,op,H,grp,j,it,out)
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
                          and np.all(abs(ar)<=abs(A)+.000035) and abs(ar[[1,3,5],1]).mean()<=abs(A[[1,3,5],1]).mean()-op['minimum_area_descent'])
                    bb=None;ss=None
                    if ok:
                        bb=contacts([f[0] for f in trial],H,op['r']);ok=np.all(bb<=np.maximum(0,ball0+1.5e-7))
                    if ok:
                        new_m=old.middle.systems(pts,fixed,op['load_count']);ss=np.array([m['ratios'].max() for m in new_m])
                        ok=np.all(ss<=S+.0002) and ss.max()<=S.max()+.0001
                    emit('trial',index=j,iteration=it,radius=radius,alpha=alpha,peak=pp.tolist(),gram=gg.tolist(),area=ar.tolist(),
                            lower_speed=float(speed),ball=None if bb is None else bb.tolist(),spectrum=None if ss is None else ss.tolist(),accepted=bool(ok))
                    if not ok:continue
                    np.savez_compressed(out/f'accepted-signed-area-focal-{j}-{it}.npz',center=np.stack([v.C for v in fields]),
                        radius=[v.r for v in fields],direction=np.stack([v.e for v in fields]),tangent=np.stack([v.v for v in fields]),mode=[v.mode for v in fields],
                        owner=owners,coeff=co,lower_speed=str(speed),index=j,time=cfg['shared_read']['times'][j])
                    for k,(d,p,(w,n),m) in enumerate(zip(D,trial,wns,new_m)):
                        d.update(W=w,**{s:p[0][s] for s in ('N','II','G','K')})
                        np.savez_compressed(out/f'late-signed-area-focal-world-{j}-{it}-{k}.npz',**{key:v for key,v in d.items() if key!='pl_reference'})
                        np.savez_compressed(out/f'late-signed-area-focal-mesh-{j}-{it}-{k}.npz',**m)
                    frames=trial;Ms=new_m;accepted=True
                    break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-signed-area-focal-*.npz'))])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
