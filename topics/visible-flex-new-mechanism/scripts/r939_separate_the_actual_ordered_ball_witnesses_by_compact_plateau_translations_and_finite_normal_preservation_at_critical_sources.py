"""Separate retained ordered rolling-ball contacts by actual finite ambient translations and curvature-support fields."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as core
import r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature as hard_cover

area,old=core.area,core.old
mirror=np.array([1.,1.,-1.])


class Plateau(core.Quadratic):
    """A constant displacement on a ball of radius .4r, C² constant outside the transition."""
    def read(self,X,order=2):
        d=X-self.C;r2=self.r**2;u=np.sum(d*d,axis=1)/r2
        t=np.clip((u-.16)/.84,0,1);h=1-t**3*(10-15*t+6*t*t)
        f=r2*h
        if order==0:return (f,)
        first=-30*t*t*(1-t)**2/.84;g=2*first[:,None]*d
        if order==1:return f,g
        second=-60*t*(1-t)*(1-2*t)/(.84**2)
        return f,g,2*first[:,None,None]*np.eye(3)+(4/r2)*second[:,None,None]*d[:,:,None]*d[:,None,:]


def full_speed(groups,fields,owners,c):
    rectangular=np.array([v.mode==3 for v in fields]);holes=np.where(~rectangular)[0]
    # Bound the ordinary polynomial collection with its exact overlap graph.
    margin=core.cert(groups,[fields[i] for i in holes],owners[holes],c[holes])
    # The support overlap of these small additional plateau columns is immaterial to this conservative sum.
    return margin-sum(Q(float(fields[k].r))*abs(Q(float(c[k])))*core.upward_root(sum(Q(float(y))**2 for y in fields[k].e))*Q(9,2) for k in np.flatnonzero(rectangular))


def source_contacts(states,H,r,count):
    rows=[]
    ff=[s[0] for s in states]
    for k,f in enumerate(ff+core.combine(ff)):
        x,n,parts=old.pairs(f,H,r,count);size=len(x);sides=[]
        for y,i,j,sg,d in parts:
            left=np.where((i<size)[:,None],1.,mirror[None,:]);right=np.where((j<size)[:,None],1.,mirror[None,:])
            a=x[i%size];b=x[j%size];na=n[i%size];nb=n[j%size]
            row=dict(loss=y,i=i,j=j,sign=sg,ray=d,left=left,right=right,x=a,z=b,N=na,M=nb,
                     layout=k,chord=np.linalg.norm(a*left-b*right,axis=1))
            D=b*right-a*left;proj=np.abs(np.sum(na*left*D,axis=1))
            row['pair_radius']=np.divide(np.sum(D*D,axis=1),2*proj,out=np.full(len(proj),np.inf),where=proj>0)
            sides.append(row)
        rows.extend(sides)
    return rows


def select(rows,cover,rmax,factor,number,flexible):
    sorted_points=sorted(((float(y),k,i) for k,row in enumerate(rows) for i,y in enumerate(row['loss'])),reverse=True)
    groups=[];track=[]
    for loss,k,i in sorted_points:
        if loss<=-2e-5:break
        row=rows[k];chord=row['chord'][i]
        for side,x,n,sg in ((0,row['x'][i],row['N'][i],row['left'][i]),(1,row['z'][i],row['M'][i],row['right'][i])):
            e=row['ray'][i]*sg;rad=min(rmax,chord*factor,.8*(x[2]-.05),cover.lower(x,rmax+.006)-.0015)
            if rad<=.007:continue
            if any(np.linalg.norm(x-v[0])<.36*min(rad,v[1]) for v in groups):continue
            d=(row['z'][i]*row['right'][i]-row['x'][i]*row['left'][i])*sg
            d-=n*np.dot(d,n);norm=np.linalg.norm(d)
            if norm<1e-11:
                ax=np.eye(3)[np.argmin(abs(n))];d=np.cross(ax,n);norm=np.linalg.norm(d)
            d/=norm;e=e/np.linalg.norm(e)
            groups.append((x.copy(),float(rad),e,d))
            track.append((k,i,side,float(loss),float(chord),float(rad)))
            if len(groups)>=number:break
        if len(groups)>=number:break
    fields=[];owners=[]
    for k,(x,r,e,d) in enumerate(groups):
        fields.append(Plateau(3,x,e,d,r));owners.append(k)
        if flexible:
            fields.append(core.Quadratic(1,x,e,d,r));owners.append(k)
            fields.append(core.Quadratic(2,x,e,d,r));owners.append(k)
    return groups,fields,np.asarray(owners,dtype=int),track


def gradient_rows(row,fields,r):
    n=len(row['loss']);m=len(fields);dr=np.zeros((n,m));translation=dr.copy()
    normal=np.zeros((n,3,m));original=row['N'];x,z=row['x'],row['z']
    for j,f in enumerate(fields):
        a,g=f.read(x,1);b=f.read(z,0)[0]
        tangent=g-(g*original).sum(axis=1)[:,None]*original
        normal[:,:,j]=-(original@f.e)[:,None]*tangent
        dx=a[:,None]*f.e*row['left']-b[:,None]*f.e*row['right']
        translation[:,j]=-np.sum(row['ray']*dx,axis=1)
        dr[:,j]=translation[:,j]-row['sign']*r*np.sum(row['ray']*normal[:,:,j]*row['left'],axis=1)
    return translation,normal,dr


def proposal(D,M,states,contacts,fields,op,mode,out,j,step):
    n=len(fields);A=[];b=[];eq=[];pinned=[];unique=set()
    peak=max(float(row['loss'].max()) for row in contacts);scale=1.e5
    ordered=sorted(((float(y),u,i) for u,row in enumerate(contacts) for i,y in enumerate(row['loss'])),reverse=True)
    for loss,u,i in ordered:
        if mode==2:break
        row=contacts[u];key=tuple(np.r_[row['x'][i],row['N'][i]])
        if key in unique:continue
        unique.add(key);pinned.append((u,i))
        if len(pinned)>=op['preserved_normals']:break
    pinpoints={tuple(np.r_[contacts[u]['x'][i],contacts[u]['N'][i]]) for u,i in pinned}
    def add(mat,rhs,t=0.):
        mat=np.atleast_2d(mat);A.append(np.column_stack((mat,np.broadcast_to(t,len(mat)))));b.extend(np.broadcast_to(rhs,len(mat)))
    for u,row in enumerate(contacts):
        translation,normal,dr=gradient_rows(row,fields,op['r'])
        ids=np.array([tuple(np.r_[pt,no]) in pinpoints for pt,no in zip(row['x'],row['N'])])
        for i in np.flatnonzero(ids):
            if (u,i) in pinned:
                # Zero full tangent component is equivalent to N·DY(source)T=0.
                for v in normal[i]:
                    norm=np.linalg.norm(v)
                    if norm>1e-13:eq.append(np.r_[v/norm,0.])
        dr[ids]=translation[ids]
        norm=np.ones(len(ids));norm[ids]=np.linalg.norm(row['ray'][ids],axis=1)
        dd=(row['x']+row['sign']*op['r']*row['N'])*row['left']-row['z']*row['right']
        support=row['loss'].copy()
        support[ids]=op['r']*norm[ids]-np.sum(row['ray'][ids]*dd[ids],axis=1)
        add(scale*dr,scale*(peak*norm-support),norm)
        add(scale*dr,scale*((max(0.,row['loss'].max())+5e-8)*norm-support))
    for d,m,(f,v,w,mu,ds) in zip(D,M,states):
        k=f['K'];dc,dg,da,dsp=core.gradients(d,m,f,v,w,mu,ds,fields)
        kmax=abs(k).max();ii,jj=np.where(abs(k)>kmax-.11)
        add(np.sign(k[ii,jj,None])*dc[ii,jj],max(1/op['r'],kmax)+.00004-abs(k[ii,jj]))
        gm=abs(mu).max();ii,jj=np.where(abs(mu)>gm-.08)
        add(np.sign(mu[ii,jj,None])*dg[ii,jj],gm+.0001-abs(mu[ii,jj]))
        ar=core.measured(d,m,ds)
        add(da,abs(ar)+.000004-ar);add(-da,abs(ar)+.000004+ar)
        add(dsp,max(m['ratios'])+.00004-m['ratios'])
    a=np.vstack(A);b=np.asarray(b);e=np.array(eq).reshape(-1,n+1)
    maxdrop=min(.70*peak*scale,4.)
    solve=linprog(np.r_[np.zeros(n),-1.],A_ub=a,b_ub=b,A_eq=e if len(e) else None,b_eq=np.zeros(len(e)) if len(e) else None,
                  bounds=[(-op['trust'],op['trust'])]*n+[(0,maxdrop)],method='highs-ds')
    c=solve.x if solve.success else np.empty(0)
    # Among physical displacements giving nearly the same decrease choose the smallest coefficient box.
    if len(c) and c[-1]>2e-3:
        target=.97*c[-1];ident=np.eye(n)
        small=np.block([[a[:,:n],np.zeros((len(a),1))],[ident,-np.ones((n,1))],[-ident,-np.ones((n,1))]])
        opt=linprog(np.r_[np.zeros(n),1.],A_ub=small,b_ub=np.r_[b-a[:,-1]*target,np.zeros(2*n)],
                    A_eq=e if len(e) else None,b_eq=np.zeros(len(e)) if len(e) else None,
                    bounds=[(-op['trust'],op['trust'])]*n+[(0,op['trust'])],method='highs-ds')
        if opt.success:c=np.r_[opt.x[:n],target]
    np.savez_compressed(out/f'ordered-core-model-{j}-{step}-{mode}.npz',A=a,b=b,E=e,pinned=np.array(pinned),solution=c,status=solve.message)
    return (c[:-1],pinned,float(c[-1])/scale) if len(c) and c[-1]>2e-3 else (None,pinned,0.)






def moving_normal_ray_limit(groups,fields,owners,c,rows,op,predicted):
    # A direction gives an explicit m valid for every smaller positive amplitude.
    raw=full_speed(groups,fields,owners,c);L=float(1-raw)+1e-12
    limit=min(1.,.18/L) if L>0 else 1.
    m=.819999999;peak=max(row['loss'].max() for row in rows);parts=[]
    for row in rows:
        x,y,n=row['x'],row['z'],row['N'];dv=np.zeros((len(x),3,3));dx=np.zeros_like(x);dy=np.zeros_like(y)
        n=n/np.linalg.norm(n,axis=1)[:,None]
        for v,f in zip(c,fields):
            if not v:continue
            f0,grad=f.read(x,1);dy+=v*f.read(y,0)[0][:,None]*f.e
            dx+=v*f0[:,None]*f.e;dv+=v*f.e[None,:,None]*grad[:,None,:]
        selector=np.eye(3)[np.argmin(abs(n),axis=1)]
        t=np.cross(n,selector);t=t/np.linalg.norm(t,axis=1)[:,None]
        P=np.stack((t,np.cross(n,t)),axis=2)
        DP=dv@P;A=P.transpose(0,2,1)@DP;b=np.einsum('nd,ndk->nk',n,DP)
        v=row['ray']/np.linalg.norm(row['ray'],axis=1)[:,None]
        tg=np.einsum('nd,ndk->nk',v*row['left'],P)
        tangent_norm=np.linalg.norm(tg,axis=1);tilt=np.linalg.norm(b,axis=1)
        error=op['r']*(tangent_norm*np.linalg.norm(A,axis=(1,2))*tilt/m+.5*(tilt/m)**2)
        old=(x+row['sign']*op['r']*n)*row['left']-y*row['right']
        new=(dx-row['sign']*op['r']*np.einsum('ndk,nk->nd',P,b))*row['left']-dy*row['right']
        initial=op['r']-np.sum(v*old,axis=1);slope=-np.sum(v*new,axis=1)
        local=max(0.,row['loss'].max())+2e-8
        parts.append((initial,slope,error,local))
    def safe(a):
        target=peak-.42*predicted*a
        return all(np.max(old+a*slope+a*a*err)<=min(target,local)+2e-12 for old,slope,err,local in parts)
    high=limit;low=0.
    if not safe(0.):return 0.,m
    if safe(high):return high,m
    for _ in range(45):
        mid=(low+high)/2
        if safe(mid):low=mid
        else:high=mid
    return .996*low,m


def check_finite_plateau():
    center=np.array([.07,-.03,.02]);r=.31;v=np.array([1.,0.,0.]);w=np.array([0.,1.,0.])
    f=Plateau(3,center,np.array([.1,.3,1.]),v,r);g=Plateau(3,center,np.array([.3,-.2,-1.]),v,r)
    point=center+r*np.array([.51,-.37,.14]);delta=2.**-14
    value,grad,hess=f.read(point[None,:]);fd=[];hd=[]
    for axis in np.eye(3):
        fp,gp=f.read((point+delta*axis)[None,:],1);fm,gm=f.read((point-delta*axis)[None,:],1)
        fd.append(float((fp[0]-fm[0])/(2*delta)));hd.append((gp[0]-gm[0])/(2*delta))
    eg=float(np.max(abs(np.asarray(fd)-grad[0])));eh=float(np.max(abs(np.asarray(hd)-hess[0])))
    W=np.zeros((6,2,3));W[0]=[point,center+r*np.array([-.41,.54,-.15])];W[1]=v;W[2]=w;N=np.broadcast_to(np.cross(v,w),(2,3)).copy()
    cols=[f,g];owners=np.array([0,1]);co=np.array([.075,.075])
    Y,Nnew=core.apply(W,N,cols,owners,co)
    oldray=np.array([.9,-.71,.33]);d=Y[0,0]+r*Nnew[0]-Y[0,1]
    true=r-np.linalg.norm(d);upper=r-np.dot(oldray,d)/np.linalg.norm(oldray)
    inside=f.read((center+.1*r*v)[None,:]);outside=f.read((center+1.1*r*v)[None,:])
    flat=max(abs(inside[0][0]-r*r),abs(inside[1]).max(),abs(inside[2]).max(),max(abs(a).max() for a in outside))
    if eg>5e-6 or eh>5e-5 or flat>1e-15 or abs(Nnew-N).max()>1e-13 or true>upper+1e-14:raise ArithmeticError(('Invalid plateau or finite normal test',eg,eh,flat))
    return dict(gradient_error=eg,hessian_error=eh,constant_core_and_exterior_error=float(flat),finite_normal_error=float(abs(Nnew-N).max()),gap=float(true),ray_upper=float(upper))


def main(cfg,src,out):
    start=time.perf_counter();log=[];op=cfg['contact_repair']
    def emit(tag,**kw):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**kw);log.append(row)
        (out/'summary.json').write_text(json.dumps(log,allow_nan=False))
        print('REGISTERED_ORDERED_CONTACT_CORES',tag,json.dumps(row,allow_nan=False),flush=True)
    emit('new_plateau_two_jet_check',**check_finite_plateau())
    for j in op['time_indices']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=(hard['X'],hard['N']);cover=hard_cover.Cover(H)
        if np.max(H[0][:192*29,2])>.05:raise ValueError('Check the true lower shoulder clearance')
        D=[];M=[];states=[];refs=[]
        for k in range(6):
            d=area.read(src,f'actual-finite-jet-field-{j}-2-{k}.npz')
            m=area.read(src,f'actual-finite-jet-mesh-{j}-2-{k}.npz');ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz')
            state=core.physical(d['W'],d['N'],d['reference_G'])
            if np.max(abs(state[0]['II']-d['II']))>5e-9:raise ValueError('Retained signed curvature orientation changed')
            d['pl_reference']=area.pl(ref['X'],ref['F']);D.append(d);M.append(m);states.append(state)
            refs.append(dict(upper=ref['P1'],lower=ref['CR']))
        for step in range(op['max_steps']):
            signed=source_contacts(states,H,op['r'],op['contacts_per_sign'])
            prefix=f'ordered-contact-witnesses-{j}-{step}'
            np.savez_compressed(out/(prefix+'.npz'),**{f'{key}_{i}':value for i,row in enumerate(signed) for key,value in row.items()})
            bb=np.array([row['loss'].max() for row in signed]);B=max(bb)
            K=np.array([abs(p[0]['K']).max() for p in states]);G=np.array([abs(p[3]).max() for p in states])
            A=np.array([core.measured(d,m,p[4]) for d,m,p in zip(D,M,states)]);S=np.array([max(m['ratios']) for m in M])
            hot=signed[int(np.argmax(bb))];i=int(np.argmax(hot['loss']))
            best_row,best_node=min(((k,int(np.argmin(row['pair_radius']))) for k,row in enumerate(signed)),key=lambda pos:signed[pos[0]]['pair_radius'][pos[1]])
            pair_upper=float(signed[best_row]['pair_radius'][best_node])
            emit('contacts',index=j,step=step,peak=float(B),all_signed=bb.tolist(),sampled_pair_radius_upper=pair_upper,pair_witness=[best_row,best_node],chord=float(hot['chord'][i]),
                 source=(hot['left'][i]*hot['x'][i]).tolist(),target=(hot['right'][i]*hot['z'][i]).tolist(),
                 normal_source=(hot['left'][i]*hot['N'][i]).tolist(),normal_target=(hot['right'][i]*hot['M'][i]).tolist(),
                 sign=int(hot['sign']),frame=int(hot['layout']),curvature=K.tolist(),metric=G.tolist(),area=A.tolist(),closed=S.tolist())
            if B<=0:break
            accepted=False
            for mode,(rmax,factor,flexible) in enumerate(op['supports']):
                groups,fields,owners,records=select(signed,cover,rmax,factor,op['groups'],bool(flexible));emit('supports',index=j,step=step,mode=mode,records=records)
                if not fields:continue
                co,pinned,predicted=proposal(D,M,states,signed,fields,op,mode,out,j,step)
                if co is None:emit('zero_direction',index=j,step=step,mode=mode);continue
                amplitudes=(1.,.55,.25,.12,.05,.02,.008)
                if mode==2:
                    top,m=moving_normal_ray_limit(groups,fields,owners,co,signed,op,predicted)
                    emit('finite_moving_normal_window',index=j,step=step,maximum=top,least_tangent_stretch=m,predicted=predicted)
                    if top<1e-5:continue
                    amplitudes=[top*a for a in (1.,.55,.25,.12,.05,.02)]
                for amp in amplitudes:
                    c=amp*co;speed=full_speed(groups,fields,owners,c)
                    if speed<=0:continue
                    normal_error=0.;actual_frozen=[];ray_upper=[]
                    for u,i in pinned:
                        contact=signed[u];x,z=contact['x'][i],contact['z'][i];n=contact['N'][i]
                        ww=np.zeros((6,2,3));ww[0]=np.stack((x,z));nn=np.stack((n,contact['M'][i]))
                        wnew,nnew=core.apply(ww,nn,fields,owners,c)
                        normal_error=max(normal_error,float(abs(nnew[0]-n).max()))
                        diff=(wnew[0,0]+contact['sign']*op['r']*nnew[0])*contact['left'][i]-wnew[0,1]*contact['right'][i]
                        actual_frozen.append(float(op['r']-np.linalg.norm(diff)))
                        ray=contact['ray'][i];ray_upper.append(float(op['r']-np.dot(ray,diff)/np.linalg.norm(ray)))
                        if actual_frozen[-1]>ray_upper[-1]+2e-12:raise ArithmeticError('Ordered-ray support is inconsistent with the true chord')
                    if normal_error>5e-8:raise ArithmeticError(('A protected source normal moved',normal_error))
                    wn=[core.apply(d['W'],p[0]['N'],fields,owners,c) for d,p in zip(D,states)]
                    new=[core.physical(w,n,d['reference_G']) for d,(w,n) in zip(D,wn)]
                    k=np.array([abs(p[0]['K']).max() for p in new]);g=np.array([abs(p[3]).max() for p in new])
                    ok=np.all(k<=np.maximum(K,1/op['r'])+.00025) and max(k)<=max(K)+.000025 and np.all(g<=G+.00018)
                    b=a=sp=None
                    if ok:
                        pts=[core.mesh_step(m,fields,owners,c) for m in M]
                        a=np.array([core.measured(d,dict(X=pt[0],F=pt[2]),p[4]) for d,pt,p in zip(D,pts,new)])
                        ok=np.all(abs(a)<=abs(A)+.000009)
                    if ok:
                        b=core.contacts([p[0] for p in new],H,op['r']).ravel()
                        ok=np.all(b<=np.maximum(0.,bb+2e-8)) and b.max()<B-max(1.e-8,B*.004)
                    if ok:
                        MM=old.middle.systems(pts,refs,op['loads']);sp=np.array([max(m['ratios']) for m in MM])
                        ok=np.all(sp<=S+.00010) and max(sp)<=max(S)+.00008
                    def vec(v):return None if v is None else v.tolist()
                    emit('trial',index=j,step=step,mode=mode,amplitude=amp,speed_lower=str(speed),metric=g.tolist(),curvature=k.tolist(),area=vec(a),
                         ordered=vec(b),closed=vec(sp),exact_source_normal_error=normal_error,direct_frozen_gaps=actual_frozen,ray_gap_upper=ray_upper,accepted=bool(ok))
                    if not ok:continue
                    np.savez_compressed(out/f'accepted-ordered-core-change-{j}-{step}.npz',center=np.stack([f.C for f in fields]),
                             radius=[f.r for f in fields],normal=np.stack([f.e for f in fields]),tangent=np.stack([f.v for f in fields]),
                             mode=[f.mode for f in fields],owner=owners,coeff=c,lower=str(speed),index=j,time=cfg['times'][str(j)])
                    for k,(d,p,(w,n),m) in enumerate(zip(D,new,wn,MM)):
                        d.update(W=w,**{key:p[0][key] for key in ('G','II','K','N')})
                        np.savez_compressed(out/f'ball-core-true-world-{j}-{step}-{k}.npz',**{key:value for key,value in d.items() if key!='pl_reference'})
                        np.savez_compressed(out/f'ball-core-true-mesh-{j}-{step}-{k}.npz',**m)
                    M=MM;states=new;accepted=True;break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-ordered-core-change*.npz'))])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
