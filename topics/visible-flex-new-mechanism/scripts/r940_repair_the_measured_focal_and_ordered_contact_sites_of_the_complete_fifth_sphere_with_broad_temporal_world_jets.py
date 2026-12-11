"""Use attained whole-cap focal and chord sites to build actual finite ambient changes."""
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import numpy as np

SIG=np.array([1.,1.,-1.])

def measures(Z,Z0,r,cylinder,return_rows=False):
    X,T=Z[:,0],Z[:,1:3]
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(1,2);G0=Z0[:,1:3]@Z0[:,1:3].swapaxes(1,2)
    B=np.einsum('nki,ni->nk',Z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    u=np.linalg.inv(np.linalg.cholesky(G));u0=np.linalg.inv(np.linalg.cholesky(G0))
    spec,V0=np.linalg.eigh(u0@G@u0.swapaxes(1,2))
    kap,V=np.linalg.eigh(u@B@u.swapaxes(1,2))
    g=np.max(abs(spec-1.),axis=1);k=r*np.max(abs(kap),axis=1)
    allx=np.vstack([X,X*SIG]);dscore=np.zeros(len(X));ends=np.zeros(len(X),int)
    for lo in range(0,len(X),64):
        dd=allx[None]-X[lo:lo+64,None]
        sq=np.einsum('ijk,ijk->ij',dd,dd);dot=np.einsum('ijk,ik->ij',dd,N[lo:lo+64])
        sq[np.arange(len(dd)),lo+np.arange(len(dd))]=np.inf
        # The mesh has one actual pole. Every distinct material pair is checked.
        if np.any(sq<=0):raise ValueError('distinct complete-sphere points have zero distance')
        p=2*r*abs(dot)/sq
        ends[lo:lo+len(dd)]=p.argmax(axis=1);dscore[lo:lo+len(dd)]=p.max(axis=1)
    cyl,site=cylinder(np.vstack((Z,Z*SIG)))
    values=np.array([g.max(),k.max(),dscore.max(),cyl])
    if not return_rows:return values
    tang1=T.swapaxes(1,2)@(u.swapaxes(1,2)@V)
    tang0=T.swapaxes(1,2)@(u0.swapaxes(1,2)@V0)/np.sqrt(spec)[:,None,:]
    return values,dict(N=N,curvature=kap,gram=spec,curve_frame=tang1,gram_frame=tang0,
                endpoint=ends,dscore=dscore,gram_error=g,focal=k,space=allx,where=site)

def make_rows(Z,A,field,r,initial,width):
    X=Z[:,0];n=len(X);rows=[]
    allowed=X[:,2]>field.H+.08*r
    if initial:allowed&=np.linalg.norm(X,axis=1)<field.L[0]-.08*r
    for kind,score in (('focal',A['focal']),('chord',A['dscore']),('gram',A['gram_error'])):
        used=[]
        for i in np.argsort(-score):
            if not allowed[i]:continue
            if (kind!='gram' and score[i]<.96) or (kind=='gram' and score[i]<.20):break
            x=X[i];normal=A['N'][i];rad=min(width*r,.86*(x[2]-field.H))
            if initial:rad=min(rad,.86*(field.L[0]-np.linalg.norm(x)))
            if rad<.06*r or any(np.linalg.norm(x-q)<.48*rad for q in used):continue
            L=np.zeros((3,3));U=np.zeros((3,3));b=np.zeros(3)
            if kind=='focal':
                eig=A['curvature'][i];frame=A['curve_frame'][i]
                U=(frame*(np.clip(eig,-.94/r,.94/r)-eig))@frame.T
            if kind=='gram':
                eig=A['gram'][i];frame=A['gram_frame'][i]
                # Initial stretching has the opposite sign in the relative Gram.
                L=(frame*np.clip(1/np.sqrt(eig)-1.,-.12,.12))@frame.T
                if initial:continue
            if kind=='chord':
                d=A['space'][A['endpoint'][i]]-x;nd=normal@d;den=d@d
                direction=np.sign(nd)*normal-2*abs(nd)*d/den
                b=direction*min(.018*rad,.08*abs(nd))
            rows.append(dict(kind=kind,center=x.tolist(),radius=float(rad),normal=normal.tolist(),
                        linear=L.tolist(),quadratic=U.tolist(),shift=b.tolist(),site=int(i),raw_peak=float(score[i])))
            used.append(x)
            if len(used)>=4:break
    return rows

def displacement(Z,rows):
    X,T=Z[:,0],Z[:,1:3];ans=np.zeros_like(Z)
    for v in rows:
        if v['kind']=='shell-turn':
            ans+=shell_turn_jet(Z,v);continue
        if v['kind']=='height-slab':
            ans+=slab_jet(Z,v);continue
        x,N,L,U,b=[np.asarray(v[k]) for k in ('center','normal','linear','quadratic','shift')]
        R=v['radius'];h=X-x;mask=(h*h).sum(axis=1)<R**2
        if not np.any(mask):continue
        d=h[mask];cut=1.-(d*d).sum(axis=1)/R**2;chi=cut**4
        grad=-8*cut[:,None]**3*d/R**2
        hcut=48*cut[:,None,None]**2*d[:,:,None]*d[:,None,:]/R**4-8*cut[:,None,None]**3*np.eye(3)/R**2
        ud=d@U.T;F=b+d@L.T+.5*(d*ud).sum(axis=1)[:,None]*N
        J=L+N[None,:,None]*ud[:,None,:];M=chi[:,None,None]*J+F[:,:,None]*grad[:,None,:]
        S=Z[mask];D=T[mask];ans[mask,0]+=chi[:,None]*F
        ans[mask,1:]+=S[:,1:]@M.swapaxes(1,2)
        for l,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
            a,bj=D[:,i],D[:,j]
            actual=(chi*np.einsum('ni,ij,nj->n',a,U,bj))[:,None]*N
            actual+=np.einsum('ni,nij,nj->n',a,hcut,bj)[:,None]*F
            actual+=(a*grad).sum(1)[:,None]*np.einsum('nij,nj->ni',J,bj)
            actual+=(bj*grad).sum(1)[:,None]*np.einsum('nij,nj->ni',J,a)
            ans[mask,l]+=actual
    return ans

def cap_lip(rows):
    q=lambda x:Fraction.from_float(float(x))
    norm=lambda x:sum(abs(q(v)) for v in np.ravel(x))
    return sum(shell_lip(v) if v['kind']=='shell-turn' else (q(v['span_z'])*2*q(2)/q(v['span_xy'])+13)*norm(v['vector']) if v['kind']=='height-slab' else
        2*norm(v['shift'])/q(v['radius'])+3*norm(v['linear'])+2*q(v['radius'])*norm(v['quadratic'])*norm(v['normal']) for v in rows)

def main(registered,cylinder,times,r,field,output,retained=None):
    if retained is not None:
        match=list(retained.parent.rglob('coupled-focal-chord-cylinder-and-metric-corrections-on-the-four-returned-fifth-sphere-layers.json'))
        if not match:
            from pathlib import Path as SystemPath
            import os
            root=SystemPath(os.environ.get('GITHUB_WORKSPACE','.'))/'auxiliary'
            match=list(root.rglob('coupled-focal-chord-cylinder-and-metric-corrections-on-the-four-returned-fifth-sphere-layers.json'))
        if len(match)>1:raise ValueError('ambiguous coupled physical parent')
        if match:
            import os
            root=Path(os.environ.get('GITHUB_WORKSPACE','.'))/'auxiliary'
            additional=list(root.rglob('joint-two-foot-and-focal-world-changes-on-the-nine-restored-fifth-sphere-layers.json'))
            if len(additional)>1:raise ValueError('ambiguous fifteen-layer physical world')
            terminal=list(root.rglob('third-order-waist-and-independent-horizontal-widths-on-the-fifteen-layer-fifth-sphere.json'))
            if terminal:
                if len(terminal)!=1 or len(additional)!=1:raise ValueError('ambiguous final whole field')
                parents=(retained,match[0],additional[0],terminal[0])
                mapped=list(root.rglob('coupled-metric-and-both-fundamental-forms-on-the-seventeen-layer-fifth-sphere.json'))
                if len(mapped)>1:raise ValueError('ambiguous measured physical and metric iterate')
                closed=list(root.rglob('new-joint-physical-and-positive-shear-movie-of-the-complete-fifth-sphere.json'))
                if len(closed)>1:raise ValueError('ambiguous material movie')
                moving=list(root.rglob('a-genuinely-variable-initial-ball-and-the-entire-fifth-sphere-movie.json'))
                if moving:
                    if len(moving)!=1 or not closed or not mapped:raise ValueError('ambiguous moving initial sphere')
                    sleeves=list(root.rglob('true-cylindrical-sleeve-from-the-changed-initial-fifth-sphere.json'))
                    checked=list(root.rglob('matched-axial-shift-and-true-cylinder-on-the-twenty-eighth-fifth-sphere.json'))
                    if checked:
                        if len(checked)!=1 or len(sleeves)!=1:raise ValueError('ambiguous paid transition')
                        rings=list(root.rglob('moving-whole-inner-latitudes-of-the-actual-changing-initial-and-final-fifth-sphere.json'))
                        if len(rings)>1:raise ValueError('ambiguous full-circle physical field')
                        return transfer_true_inner_rings(registered,cylinder,r,output,parents+(mapped[0],moving[0]),checked[0],rings[0] if rings else None)
                    if len(sleeves)>1:raise ValueError('ambiguous complete sleeve')
                    return install_cylindrical_sleeve(registered,r,output,parents+(mapped[0],moving[0]),sleeves[0] if sleeves else None)
                if closed and mapped:return move_reference_ball(registered,cylinder,r,field,output,parents+(mapped[0],),closed[0])
                if mapped:return coupled_membrane_material(registered,cylinder,r,field,output,parents+(mapped[0],))
                return continuous_trial_exchange(registered,cylinder,r,field,output,parents)
            return continue_nine(registered,cylinder,r,field,output,retained,match[0],additional[0] if additional else None)
        return exchange(registered,cylinder,times,r,field,output,retained)
    times=np.asarray(times);audit=np.unique(np.r_[times,(times[:-1]+times[1:])/2])
    def mesh(n,m,offset):
        yy,vv=np.meshgrid(np.unique(np.r_[.001,.012,.065,.125,.42,.715,.954,.988,.9974,
              (np.arange(n)+offset)/n]),(np.arange(m)+offset)/m,indexing='ij')
        return np.vstack([np.c_[yy.ravel(),vv.ravel()],[1.,0.]])
    sites=np.vstack([mesh(13,31,.379)[:-1],mesh(17,39,.693)])
    ZA=[registered(float(t),sites) for t in audit]
    cylinders=[cylinder(float(t),sites) for t in audit]
    coeff_path=Path(output)/'actual-curvature-and-chord-repairs-at-the-restored-fifth-sphere-pole.json'
    prefix=[];history=[];parents=[v.copy() for v in ZA]
    def score(V):
        return float(V[0]+1.8*max(V[1]-1.,0)+1.3*max(V[2]-1.,0)+1.6*max(V[3],0.))
    def check(P):
        sections=np.stack([measures(z,P[0],r,cy) for z,cy in zip(P,cylinders)])
        return sections.max(axis=0),sections
    best,ss=check(parents)
    def save():
        tmp=coeff_path.with_suffix('.tmp');tmp.write_text(json.dumps({'times':times.tolist(),'initial_and_late_sections':'full physical XYZ with spatially protected lower collar','material':sites.tolist(),'source_input':'16511835721','accepted_world_layers':prefix,'independent_combined_mesh_max':best.tolist(),'sections':ss.tolist(),'trials':history},separators=(',',':')));tmp.replace(coeff_path)
    save();print('COMPLETE FIFTH AMBIENT BASE',best,flush=True)
    for epoch in range(4):
        rows_at=[measures(parents[2*i],parents[0],r,cylinders[2*i],True)[1] for i in range(len(times))]
        found=False
        for width in (1.0,.52,1.75):
            allrows=[make_rows(parents[2*i],a,field,r,i==0,width) for i,a in enumerate(rows_at)]
            for kinds in (('focal','chord','gram'),('focal','chord'),('gram',)):
                rows=[[v for v in batch if v['kind'] in kinds] for batch in allrows]
                bound=max(map(cap_lip,rows),default=Fraction())
                if not bound:continue
                # The coefficient is an exact power of two. Each actual layer is a
                # global diffeomorphism and fixes the protected waist and D0 ball boundary.
                start=0
                while bound/2**start>=Fraction(3,4):start+=1
                loads=[]
                for j,z in enumerate(parents):
                    a=displacement(z,rows[j//2])
                    if j%2:a=(a+displacement(z,rows[j//2+1]))/2
                    loads.append(a)
                for k in range(start,start+4):
                    gain=2.**-k;trial=[z+gain*d for z,d in zip(parents,loads)]
                    peak,section=check(trial);accept=score(peak)<score(best)-1e-9
                    history.append({'epoch':epoch,'width':width,'kinds':kinds,'gain':gain,'actual_max':peak.tolist(),'accepted':accept})
                    if accept:
                        parents=trial;best=peak;ss=section;prefix.append({'gain':gain,'knots':rows,'lip_upper':float(bound/2**k)+1e-15})
                        found=True;save();print('ATTAINED COMPLETE FIFTH AMBIENT WORLD',len(prefix),best,flush=True);break
                if found:break
            if found:break
        save()
        if not found:break

    if prefix:
        hold=mesh(21,49,.527);unseen=np.unique(np.r_[np.linspace(0.,1.,19),.041,.582,.839])
        allz=[];cys=[]
        for t in unseen:
            t=float(t);z=registered(t,hold);j=max(0,min(len(times)-2,np.searchsorted(times,t,side='right')-1))
            s=(t-times[j])/(times[j+1]-times[j])
            for layer in prefix:
                a=displacement(z,layer['knots'][j]);b=displacement(z,layer['knots'][j+1])
                z=z+layer['gain']*((1-s)*a+s*b)
            allz.append(z);cys.append(cylinder(t,hold))
        result=np.stack([measures(z,allz[0],r,cy) for z,cy in zip(allz,cys)])
        f=coeff_path.with_name('independent-spacetime-sites-after-broad-fifth-sphere-world-repairs.json')
        f.write_text(json.dumps({'times':unseen.tolist(),'sites':hold.tolist(),'physical_maxima':result.tolist(),
                    'complete_sample_peak':result.max(0).tolist(),'accepted_layers':len(prefix)}))
        print('INDEPENDENT COMPLETE FIFTH AMBIENT WORLD',len(prefix),result.max(0),flush=True)

def interpolate_layer(z,t,ts,layer):
    tr=np.asarray(layer.get('times',ts));j=max(0,min(len(tr)-2,np.searchsorted(tr,t,side='right')-1))
    w=(t-tr[j])/(tr[j+1]-tr[j]);a=displacement(z,layer['knots'][j])
    if w:a=(1-w)*a+w*displacement(z,layer['knots'][j+1])
    return z+layer['gain']*a

def active_signature(z,z0,A,idx,end,sgn,cy,ci,r):
    T=z[idx,1:3];T0=z0[idx,1:3]
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    g=T@T.swapaxes(1,2);g0=T0@T0.swapaxes(1,2)
    b=np.einsum('nki,ni->nk',z[idx,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    h=np.linalg.inv(np.linalg.cholesky(g));q=np.linalg.inv(np.linalg.cholesky(g0))
    gr=np.linalg.eigvalsh(q@g@q.swapaxes(1,2))-1.;k=r*np.linalg.eigvalsh(h@b@h.swapaxes(1,2))
    d=np.vstack([z[:,0],z[:,0]*SIG])[end]-z[idx,0]
    f=sgn*2*r*(n*d).sum(1)/(d*d).sum(1)
    return np.r_[-gr[:,0],gr[:,1],-k[:,0],k[:,1],f,cy(np.vstack((z[ci],z[ci]*SIG)))[0]]

def scale_rows(rows,factor):
    result=[]
    for row in rows:
        if row['kind']=='shell-turn':
            result.append(dict(row,mixture=float(row['mixture']*factor)));continue
        keys=('vector',) if row['kind']=='height-slab' else ('linear','quadratic','shift')
        result.append(dict(row,**{k:(np.asarray(row[k])*factor).tolist() for k in keys}))
    return result

def exchange(registered,cylinder,times,r,field,output,physical_archive):
    from scipy.optimize import linprog
    old=json.loads(physical_archive.read_text());previous=old['accepted_world_layers']
    if len(previous)!=4 or old['source_input']!='16511835721':raise ValueError('wrong four-layer physical parent')
    indep=json.loads((physical_archive.parent/'independent-spacetime-sites-after-broad-fifth-sphere-world-repairs.json').read_text())
    p=np.asarray(indep['physical_maxima']);orig=np.array(old['times'])
    chosen=np.unique(np.argsort(p,axis=0)[-2:].ravel());extra=np.asarray(indep['times'])[chosen]
    ts=np.unique(np.r_[orig,extra]);coords=[np.asarray(old['material']),np.asarray(indep['sites'])]
    # The same geometric pole occurs in each grid. Only its true material label is merged.
    sites=np.unique(np.vstack(coords),axis=0);path=Path(output)/'coupled-focal-chord-cylinder-and-metric-corrections-on-the-four-returned-fifth-sphere-layers.json'
    def restore(t,q):
        z=registered(float(t),q)
        for layer in previous:z=interpolate_layer(z,float(t),orig,layer)
        return z
    Z=[restore(t,sites) for t in ts];cys=[cylinder(float(t),sites) for t in ts]
    prefix=[];rec=[];all_peaks=[]
    def geom(Z,full=False):
        rows=[measures(z,Z[0],r,cy,True) for z,cy in zip(Z,cys)]
        return np.stack([v[0] for v in rows]),[v[1] for v in rows]
    peaks,pinfo=geom(Z);peak=peaks.max(axis=0)
    def save():
        f=path.with_suffix('.tmp');f.write_text(json.dumps(dict(parent='16512573704',times=ts.tolist(),
          retained_physical_layers=len(previous),accepted_world_layers=prefix,actual_peak=peak.tolist(),
          actual_phase_peaks=peaks.tolist(),phase_times=ts.tolist(),rejected_hotspots=all_peaks,
          trials=rec),separators=(',',':')));f.replace(path)
    save();print('FOUR FULL FIFTH LAYERS ON UNION OF BOTH RETURNED CONTACT NETS',peak.tolist(),flush=True)
    def cost(v):return float(v@[1.,1.8,1.3,1.6]) # comparison constants at the active parent cancel
    hot=[set() for _ in ts]
    for epoch in range(5):
        packs=[];dims=[];sig=[]
        for j,(t,z,A) in enumerate(zip(ts,Z,pinfo)):
            ci=int(np.argmin(np.abs(sites-np.asarray(A['where']['material'])).sum(1)))
            ids={ci}
            for scores in (A['focal'],A['dscore'],A['gram_error']):
                ids.update(np.argsort(scores)[-10:].tolist())
            ids.update(hot[j]);idx=np.asarray(sorted(ids),int)
            end=A['endpoint'][idx];dd=A['space'][end]-z[idx,0];sgn=np.sign((A['N'][idx]*dd).sum(1))
            cy=cylinder(float(t),sites[[ci]])
            arg=(A,idx,end,sgn,cy,[ci],r)
            v=active_signature(z,Z[0],*arg)
            tags=np.r_[np.zeros(2*len(idx),int),np.ones(2*len(idx),int),np.full(len(idx),2),3].astype(int)
            dirs=[]
            for width in (.65,1.5):
                candidates=make_rows(z,A,field,r,j==0,width)
                x=z[ci,0];rad=min(width*r,.8*(x[2]-field.H))
                if j==0:rad=min(rad,.8*(field.L[0]-np.linalg.norm(x)))
                if rad>.035*r:
                    for shift in (-1,1):
                        candidates.append(dict(kind='cylinder'+str(shift),center=x.tolist(),radius=float(rad),
                          normal=A['N'][ci].tolist(),linear=np.zeros((3,3)).tolist(),quadratic=np.zeros((3,3)).tolist(),
                          shift=[0.,0.,shift*.025*rad],site=ci,raw_peak=float(peaks[j,3])))
                for kind in ('focal','chord','gram','cylinder-1','cylinder1'):
                    uu=[s for s in candidates if s['kind']==kind];factor=1
                    if not uu:continue
                    while cap_lip(uu)/factor>=Fraction(1,2):factor*=2
                    uu=scale_rows(uu,1./factor);dirs.append((uu,displacement(z,uu)))
            sig.append((arg,v,tags));packs.append(dirs);dims.append(len(dirs))
        starts=np.r_[0,np.cumsum(dims)];nv=int(starts[-1]);cons=[];rhs=[];step=2e-5
        for j,((arg,v,tags),z) in enumerate(zip(sig,Z)):
            M=np.zeros((len(v),nv+4));M[np.arange(len(v)),nv+tags]=-1.
            for col,(_,d) in enumerate(packs[j]):
                M[:,starts[j]+col]=(active_signature(z+step*d,Z[0],*arg)-active_signature(z-step*d,Z[0],*arg))/(2*step)
            for col,(_,d0) in enumerate(packs[0]):
                M[:,col]+=(active_signature(z,Z[0]+step*d0,*arg)-active_signature(z,Z[0]-step*d0,*arg))/(2*step)
            cons.extend(M);rhs.extend(-v)
            m=np.zeros(nv+4);m[starts[j]:starts[j+1]]=1
            cons.append(m);rhs.append(1.)
        lp=linprog(np.r_[np.full(nv,1e-7),1.,1.8,1.3,1.6],A_ub=np.asarray(cons),b_ub=rhs,
                   bounds=[(0,1)]*nv+[(0,None),(1,None),(1,None),(0,None)],method='highs')
        if not lp.success:rec.append(dict(status=lp.message));save();break
        bank=[]
        for j,pak in enumerate(packs):
            combined=[]
            for w,(rows,d) in zip(lp.x[starts[j]:starts[j+1]],pak):
                if w>1e-10:combined+=scale_rows(rows,min(1.,max(0.,w)))
            bank.append(combined)
        if max(map(cap_lip,bank),default=Fraction())>=Fraction(3,4):raise ArithmeticError('ambient map slope')
        moves=[displacement(z,rr) for z,rr in zip(Z,bank)];ok=False
        for k in range(7):
            gain=2.**-k;trial=[z+gain*d for z,d in zip(Z,moves)];pp,info=geom(trial);val=pp.max(0)
            rec.append(dict(epoch=epoch,gain=gain,actual=val.tolist()))
            for j,I in enumerate(info):
                for key in ('gram_error','dscore','focal'):
                    ids=np.argsort(I[key])[-2:];hot[j].update(ids.tolist())
                    if key=='dscore':hot[j].update((I['endpoint'][ids]%len(sites)).tolist())
                hot[j].add(int(np.argmin(np.abs(sites-np.asarray(I['where']['material'])).sum(1))))
            if cost(val)<cost(peak)-1.e-7:
                prefix.append(dict(times=ts.tolist(),gain=gain,knots=bank));Z=trial;peaks=pp;pinfo=info;peak=val;ok=True
                print('ATTAINED COUPLED FIFTH CONTACT CORRECTION',len(prefix),peak.tolist(),flush=True)
                break
        all_peaks.append([[float(ts[j]),sites[sorted(v)].tolist()] for j,v in enumerate(hot)])
        save()
        if not ok and epoch>1:break
    if not prefix:return
    y,v=np.meshgrid(np.unique(np.r_[.0008,.027,.118,.549,.843,.974,.9991,(np.arange(25)+.271)/25]),(np.arange(57)+.615)/57,indexing='ij')
    q=np.vstack((np.c_[y.ravel(),v.ravel()],[1.,0.]));zz=None;test=[]
    for t in np.unique(np.r_[0.,1.,(ts[:-1]+ts[1:])/2,np.linspace(0.,1.,27)]):
        z=restore(t,q)
        for layer in prefix:z=interpolate_layer(z,t,ts,layer)
        if zz is None:zz=z
        v=measures(z,zz,r,cylinder(float(t),q));test.append([float(t),*v.tolist()])
    pp=path.with_name('independent-new-spacetime-fifth-cap-geometric-exchange.json')
    pp.write_text(json.dumps(dict(sections=test,sites=q.tolist())))
    print('OTHER TIME AND MATERIAL GRID AFTER COUPLED FIFTH CONTACTS',np.max(np.asarray(test)[:,1:],axis=0).tolist(),flush=True)

def pair_loaded_rows(z,A,field,r,initial):
    # A unit chord direction in the real upper sheet, with its reflected endpoint pulled back.
    n=len(z);out=[];wheres=[];X=z[:,0]
    def make(kind,i,N,w,b,L,U):
        x=X[i];d=min(w*r,.94*(x[2]-field.H))
        if initial:d=min(d,.94*(field.L[0]-np.linalg.norm(x)))
        if d<=.00025*r:return
        row=dict(kind=kind,center=x.tolist(),radius=float(d),normal=N.tolist(),
                 shift=(d*b).tolist(),linear=L.tolist(),quadratic=(U/r).tolist(),
                 site=int(i),raw_peak=float(A['dscore'][i]))
        cap=cap_lip([row]);parts=1
        while cap/parts>=Fraction(1,2):parts*=2
        out.append(scale_rows([row],1/parts))
    order=np.argsort(-A['dscore']);used=[];zero=np.zeros(3);O=np.zeros((3,3))
    for i in order:
        j=int(A['endpoint'][i]);j0=j%n
        if j0==i and not j>=n:raise ValueError('identical foot')
        x=X[i];d=A['space'][j]-x;ell=np.linalg.norm(d);v=d/ell;N=A['N'][i]
        sig=1. if v@N>=0 else -1.;nv=v@N;tan=v-nv*N
        if any(np.linalg.norm(x-u)<.09*r and np.linalg.norm(A['space'][j]-vv)<.09*r for u,vv in used):continue
        if len(used)>=5:break
        used.append((x,A['space'][j]));wheres.append(dict(i=int(i),j=j0,mirror=bool(j>=n),
          ratio=float(A['dscore'][i]),chord_length=ell,normal_dot=nv,
          upper_heights=[float(X[i,2]-field.H),float(X[j0,2]-field.H)],
          ball_clearance=[float(field.L[0]-np.linalg.norm(X[k])) for k in (i,j0)]))
        # Negative directional derivative for d = Xq-Xp. The change at p is the
        # negative of the one at q; normals and vectors at a reflected q use SIG.
        gp=sig*N-2*abs(nv)*v;uq=SIG if j>=n else np.ones(3);Nt=A['N'][j0]
        tangent=tan/max(1e-15,np.linalg.norm(tan))
        for width in (.72,2.3):
            make('foot',i,N,width,.045*gp,O,O)
            make('other',j0,Nt,width,-.045*gp*uq,O,O)
            # Tilt n towards -sgn(n.d) times the tangential part of d at this foot.
            make('tilt',i,N,width,zero,.14*sig*np.outer(N,tangent),O)
            make('curved',i,N,width,zero,O,-.32*sig*np.outer(tangent,tangent))
            make('stretch',i,N,width,zero,.10*np.outer(tangent,tangent),O)
    # Curvature and all spectral eigenvectors stay available as joint directions.
    for width in (.85,2.):
        candidates=make_rows(z,A,field,r,initial,width)
        for kind in ('focal','gram'):
            group=[v for v in candidates if v['kind']==kind]
            if not group:continue
            parts=1
            while cap_lip(group)/parts>=Fraction(1,2):parts*=2
            out.append(scale_rows(group,1./parts))
    return out,wheres

def continue_nine(registered,cylinder,r,field,output,physical_archive,last,both=None):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    main=json.loads(physical_archive.read_text());prefix0=main['accepted_world_layers']
    old=json.loads(last.read_text());prefix1=old['accepted_world_layers']
    if len(prefix0)!=4 or len(prefix1)!=5:raise ValueError('nine complete old layers required')
    ed=json.loads((last.parent/'independent-new-spacetime-fifth-cap-geometric-exchange.json').read_text())
    mid=json.loads((physical_archive.parent/'independent-spacetime-sites-after-broad-fifth-sphere-world-repairs.json').read_text())
    vv=np.asarray(ed['sections']);times=np.unique(np.r_[old['times'],vv[np.argsort(vv[:,1:],axis=0)[-2:].ravel(),0]])
    sites=np.unique(np.vstack((main['material'],mid['sites'],ed['sites'])),axis=0)
    prefix2=[]
    if both:
        body=json.loads(both.read_text());prefix2=body['accepted_world_layers']
        if len(prefix2)!=6:raise ValueError('six additional actual two-foot layers required')
        newer=json.loads((both.parent/'distinct-material-and-time-pairs-on-the-attained-paired-foot-world.json').read_text())
        price=np.asarray(newer['price'])
        times=np.unique(np.r_[body['times'],price[np.argsort(price[:,1:],axis=0)[-2:].ravel(),0]])
        sites=np.unique(np.vstack((sites,newer['sites'])),axis=0)
    def base(t,p):
        z=registered(float(t),p)
        for a in prefix0:z=interpolate_layer(z,t,main['times'],a)
        for a in prefix1:z=interpolate_layer(z,t,old['times'],a)
        for a in prefix2:z=interpolate_layer(z,t,body['times'],a)
        return z
    Z=[base(t,sites) for t in times];cy=[cylinder(float(t),sites) for t in times]
    def scan(zz):
        g=[measures(q,zz[0],r,c,True) for q,c in zip(zz,cy)];return np.stack([v[0] for v in g]),[v[1] for v in g]
    score,info=scan(Z);peak=score.max(0);initial=peak.copy();layers=[];trials=[];provenance=[];hot=[set() for _ in times]
    path=Path(output)/'joint-two-foot-and-focal-world-changes-on-the-nine-restored-fifth-sphere-layers.json'
    if both:path=Path(output)/'third-order-waist-and-independent-horizontal-widths-on-the-fifteen-layer-fifth-sphere.json'
    def save():
        f=path.with_suffix('.tmp');f.write_text(json.dumps(dict(times=times.tolist(),actual=peak.tolist(),initial=initial.tolist(),
           accepted_world_layers=layers,checks=trials,contact_pairs=provenance),separators=(',',':')));f.replace(path)
    def merit(v):return max(v[1]-1,v[2]-1,3*v[3])+.26*(max(0,v[1]-1)+max(0,v[2]-1))+ .03*v[0]+.5*max(0,v[3])
    print('ATTAINED PHYSICAL LAYERS ON MEASURED CONTACT GRIDS',9+len(prefix2),sites.shape,len(times),peak.tolist(),flush=True);save()
    for epoch in range(6 if not both else 9):
        prepared=[];st=0
        for j,(z,a) in enumerate(zip(Z,info)):
            dirs,loc=pair_loaded_rows(z,a,field,r,j==0)
            for v in loc:
                v['p']=sites[v['i']].tolist();v['q']=sites[v['j']].tolist()
            if epoch==0 and loc and loc[0]['ratio']>1.:
                print('ACTUAL TWO-FOOT LOCATION',float(times[j]),loc[0],flush=True)
            provenance.append(dict(t=float(times[j]),epoch=epoch,pairs=loc))
            ci=int(np.argmin(abs(sites-np.asarray(a['where']['material'])).sum(axis=1)))
            if both:
                dirs=slab_family(z,a,field,r,j==0,ci)
                # Normalize the exact bound before the positive convex mixture at each time.
                dirs=[scale_rows(d,float(Fraction(1,2)/max(Fraction(1,2),cap_lip(d)))*.999) for d in dirs]
            idx=set(hot[j]);idx.add(ci)
            for s in ('focal','dscore','gram_error'):idx.update(np.argsort(-a[s])[:16].tolist())
            for v in loc:idx.update((v['i'],v['j']))
            ix=np.array(sorted(idx),int);en=a['endpoint'][ix];sg=np.sign(((a['space'][en]-z[ix,0])*a['N'][ix]).sum(1))
            args=(a,ix,en,sg,cylinder(float(times[j]),sites[[ci]]),[ci],r)
            v=active_signature(z,Z[0],*args)
            # Only active sites and the indicated chord endpoints enter each Jacobian.
            # Rebuild a compact local signature and avoid retaining a full field per column.
            deriv=[displacement(z,d) for d in dirs] if not both else []
            if both:
                sub=np.unique(np.r_[ix,en%len(z),ci]);where=np.searchsorted(sub,ix)
                e0=np.searchsorted(sub,en%len(z))+len(sub)*(en>=len(z))
                args=(a,where,e0,sg,cylinder(float(times[j]),sites[[ci]]),[int(np.searchsorted(sub,ci))],r)
                argshort=(args,sub,ix)
                deriv=[displacement(z[sub],d) for d in dirs]
                packed_args=argshort
            else:packed_args=args
            tag=np.repeat([0,1,2,3],[2*len(ix),2*len(ix),len(ix),1])
            prepared.append((st,dirs,deriv,packed_args,v,tag));st+=len(dirs)
        rr=[];cc=[];dat=[];rhs=[];eps=1e-5;nv=st
        for j,(st,dirs,der,args,v,tag) in enumerate(prepared):
            offset=len(rhs);z=Z[j];z0=Z[0]
            if both:
                args,sub,_=args;z=z[sub];z0=z0[sub]
            def column(index,values):
                nz=np.flatnonzero(values);rr.extend(offset+nz);cc.extend([index]*len(nz));dat.extend(values[nz])
            for i,d in enumerate(der):
                column(st+i,(active_signature(z+eps*d,z0,*args)-active_signature(z-eps*d,z0,*args))/(2*eps))
            for i,d in enumerate(prepared[0][2]):
                column(i,(active_signature(z,Z[0]+eps*d,*args)-active_signature(z,Z[0]-eps*d,*args))/(2*eps))
            rr.extend(offset+np.arange(len(v)));cc.extend(nv+tag);dat.extend([-1.]*len(v));rhs.extend(-v)
            rr.extend([len(rhs)]*len(dirs));cc.extend(st+np.arange(len(dirs)));dat.extend([1.]*len(dirs));rhs.append(1.)
        for k,w,off in ((1,1.,1.),(2,1.,1.),(3,3.,0.)):
            rr.extend([len(rhs)]*2);cc.extend([nv+k,nv+4]);dat.extend([w,-1]);rhs.append(w*off)
        a=csr_matrix((dat,(rr,cc)),shape=(len(rhs),nv+5))
        lp=linprog(np.r_[np.full(nv,2e-8),.03,.26,.26,.5,1.],A_ub=a,b_ub=rhs,
           bounds=[(0,1)]*nv+[(0,None),(1,None),(1,None),(0,None),(0,None)],method='highs')
        if not lp.success:trials.append(dict(lp=lp.message));save();break
        bank=[]
        for st,ds,*_ in prepared:
            bank.append([row for i,d in enumerate(ds) if lp.x[st+i]>1e-10 for row in scale_rows(d,min(1.,lp.x[st+i]))])
        if max(map(cap_lip,bank))>=Fraction(3,4):raise ArithmeticError('global slope bound')
        dz=[displacement(z,rows) for z,rows in zip(Z,bank)];yes=False
        for k in range(6):
            gain=2.**-k;trial=[z+gain*d for z,d in zip(Z,dz)];pp,ii=scan(trial);v=pp.max(0)
            trials.append(dict(epoch=epoch,gain=gain,scores=v.tolist()))
            for j,a in enumerate(ii):
                for name in ('focal','dscore','gram_error'):hot[j].update(np.argsort(-a[name])[:3].tolist())
            if merit(v)<merit(peak)-1e-7 and v[0]<initial[0]+.006:
                layers.append(dict(times=times.tolist(),gain=gain,knots=bank));Z=trial;score,info,peak=pp,ii,v;yes=True
                print('ATTAINED CYLINDRICAL OR TWO-FOOT WHOLE WORLD',len(layers),v.tolist(),flush=True);break
        save()
        if not yes and epoch>=1:break
    if layers:
        ny,nu,sy,su=(29,63,.811,.385) if both else (27,59,.339,.741)
        y,u=np.meshgrid(np.unique(np.r_[.00072,.006,.023,.094,.615,.855,.979,.9984,(np.arange(ny)+sy)/ny]),(np.arange(nu)+su)/nu,indexing='ij')
        q=np.vstack([np.c_[y.ravel(),u.ravel()],[1.,0.]]);first=None;vals=[]
        for t in np.unique(np.r_[np.linspace(0.,1.,23),(times[:-1]+times[1:])*.5]):
            z=base(t,q)
            for v in layers:z=interpolate_layer(z,t,times,v)
            if first is None:first=z
            vals.append([float(t),*measures(z,first,r,cylinder(float(t),q)).tolist()])
        path.with_name('independent-whole-cap-check-with-third-order-waist-slabs.json' if both else 'distinct-material-and-time-pairs-on-the-attained-paired-foot-world.json').write_text(json.dumps(dict(sites=q.tolist(),price=vals)))
        print('DISTINCT TWO-FOOT AND TIME TEST',np.max(np.array(vals)[:,1:],axis=0).tolist(),flush=True)

def slab_jet(z,source):
    # L f((z-a)/L) times an independent horizontal bump. The complete waist two-jet is zero.
    root=np.asarray(source['origin']);R=source['span_xy'];L=source['span_z'];a=source['lower_z']
    vec=np.asarray(source['vector']);xyz=z[:,0];h=xyz[:,:2]-root;u=(xyz[:,2]-a)/L
    v=1.-np.sum(h*h,axis=1)/R**2;sel=(u>0)&(u<1)&(v>0)
    out=np.zeros_like(z)
    if not np.any(sel):return out
    s=u[sel];p=1-s
    f=64*s**3*p**4;fp=64*s**2*p**3*(3-7*s)
    fpp=64*(6*s*p**4-24*s**2*p**3+12*s**3*p**2)
    w=v[sel];d=h[sel];k=w**4
    dk=-8*w[:,None]**3*d/R**2
    ddk=48*w[:,None,None]**2*d[:,:,None]*d[:,None,:]/R**4-8*w[:,None,None]**3*np.eye(2)/R**2
    grad=np.c_[L*f[:,None]*dk,fp*k]
    Hess=np.zeros((len(s),3,3));Hess[:,:2,:2]=L*f[:,None,None]*ddk
    Hess[:,2,:2]=Hess[:,:2,2]=fp[:,None]*dk;Hess[:,2,2]=fpp*k/L
    zz=z[sel];val=np.empty((len(s),6));val[:,0]=L*f*k
    val[:,1:]=np.einsum('nki,ni->nk',zz[:,1:],grad)
    for l,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
        val[:,l]+=np.einsum('ni,nij,nj->n',zz[:,1+i],Hess,zz[:,1+j])
    out[sel]=val[:,:,None]*vec
    return out

def slab_family(z,A,field,r,initial,cylinder_site):
    if initial:return []
    coords=z[:,0];out=[];ids=[cylinder_site]
    for key in ('dscore','focal','gram_error'):
        selected=[]
        for i in np.argsort(-A[key]):
            if all(np.linalg.norm(coords[i]-coords[j])>.30*r for j in selected):
                selected.append(int(i))
            if len(selected)>=3:break
        ids.extend(selected)
    for i in sorted(set(ids)):
        p=coords[i];above=p[2]-field.H
        if above<=0:continue
        # The horizontal footprint is independent of the vertical distance to the protected waist.
        for R,L,fraction in ((1.7*r,min(4*r,max(.26*r,4.4*above)),.23),
                              (2.3*r,min(3*r,max(.45*r,2.7*above)),.53)):
            lower=max(field.H,p[2]-fraction*L)
            for sign in (1.,-1.):
                for vec in np.eye(3):
                    row=dict(kind='height-slab',origin=p[:2].tolist(),lower_z=float(lower),
                        span_z=float(L),span_xy=float(R),vector=(sign*.05*vec).tolist(),site=i)
                    out.append([row])
    return out

def fast_contact(z,z0,r,cy):
    # Every omitted chord has ratio at most .86 by |n.d| <= |d|.
    from scipy.spatial import cKDTree
    X=z[:,0];T=z[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(1,2);T0=z0[:,1:3];G0=T0@T0.swapaxes(1,2)
    b=np.einsum('nki,ni->nk',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    h=np.linalg.inv(np.linalg.cholesky(G));h0=np.linalg.inv(np.linalg.cholesky(G0))
    f,U=np.linalg.eigh(h@b@h.swapaxes(1,2));g,V=np.linalg.eigh(h0@G@h0.swapaxes(1,2))
    space=np.vstack((X,X*SIG));tree=cKDTree(space);end=np.zeros(len(X),int);ch=np.zeros(len(X))
    for j in range(0,len(X),128):
        ids=np.arange(j,min(j+128,len(X)));lst=tree.query_ball_point(X[ids],2*r/.86*(1+1e-12),return_sorted=True)
        cnt=np.fromiter(map(len,lst),int);i=np.repeat(ids,cnt);k=np.concatenate(lst);d=space[k]-X[i]
        norm2=np.einsum('ni,ni->n',d,d)
        if np.any((norm2==0)&(k!=i)):raise ArithmeticError('coincident distinct material points')
        norm2[i==k]=np.inf;v=2*r*abs(np.einsum('ni,ni->n',N[i],d))/norm2
        start=np.r_[0,np.cumsum(cnt)[:-1]];vx=np.maximum.reduceat(v,start)
        ids0=np.minimum.reduceat(np.where(v==np.repeat(vx,cnt),np.arange(len(v)),len(v)),start)
        end[ids]=k[ids0];ch[ids]=vx
        invalid=end[ids]==ids
        if np.any(invalid):end[ids[invalid]]=tree.query(X[ids[invalid]],k=2)[1][:,1]
    cyl,where=cy(np.vstack((z,z*SIG)));er=abs(g-1).max(1);fc=r*abs(f).max(1)
    return np.array([er.max(),fc.max(),max(.86,ch.max()),cyl]),dict(
        N=N,curvature=f,gram=g,curve_frame=T.swapaxes(1,2)@(h.swapaxes(1,2)@U),
        gram_frame=T.swapaxes(1,2)@(h0.swapaxes(1,2)@V)/np.sqrt(g)[:,None,:],
        endpoint=end,dscore=ch,gram_error=er,focal=fc,space=space,where=where)

def continuous_trial_exchange(registered,cylinder,r,field,output,paths):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    bodies=[json.loads(p.read_text()) for p in paths]
    if [len(b['accepted_world_layers']) for b in bodies]!=[4,5,6,2]:raise ValueError('complete seventeen-layer chain required')
    def restore(t,q):
        z=registered(float(t),q)
        for b in bodies:
            for a in b['accepted_world_layers']:z=interpolate_layer(z,t,b['times'],a)
        return z
    joins=['independent-spacetime-sites-after-broad-fifth-sphere-world-repairs.json',
      'independent-new-spacetime-fifth-cap-geometric-exchange.json','distinct-material-and-time-pairs-on-the-attained-paired-foot-world.json',
      'independent-whole-cap-check-with-third-order-waist-slabs.json']
    sets=[json.loads((p.parent/q).read_text()) for p,q in zip(paths,joins)]
    previous=np.vstack([bodies[0]['material'],*[a['sites'] for a in sets]])
    ts=np.asarray(bodies[-1]['times']);price=np.asarray(sets[-1]['price'])
    times=np.unique(np.r_[ts,price[np.argsort(price[:,1:],axis=0)[-3:].ravel(),0]])
    y,u=np.meshgrid(np.r_[.0013,.007,.016,.030,.107,.419,.571,.91,.984,.9971,
                                      (np.arange(27)+.426)/27],(np.arange(59)+.754)/59,indexing='ij')
    independent=np.vstack((np.c_[y.ravel(),u.ravel()],[1.,0.]))
    sites=np.unique(np.vstack((previous,independent)),axis=0)
    # Independent time locations also enter every trial; columns are interpolated from
    # the two bracketing physical knots, including at real rejected off-knot extrema.
    tm=np.unique(np.r_[times,.033,.153,.311,.493,.719,.862,.957,
                                 (times[:-1:3]+times[1::3])/2])
    def weights(t):
        j=np.searchsorted(times,t,side='right')-1;j=np.clip(j,0,len(times)-2)
        a=(t-times[j])/(times[j+1]-times[j])
        return [(k,v) for k,v in ((int(j),1-a),(int(j+1),a)) if v>0]
    def parent(t):return restore(t,sites)
    Z=[parent(t) for t in tm];cy=[cylinder(float(t),sites) for t in tm]
    def scan(zz):
        val=[fast_contact(z,zz[0],r,a) for z,a in zip(zz,cy)]
        return np.array([p for p,_ in val]),[s for _,s in val]
    check=np.arange(0,min(241,len(sites)));t0=tm[len(tm)//2]
    zc=Z[len(tm)//2][check];cy0=cylinder(float(t0),sites[check])
    fast=fast_contact(zc,Z[0][check],r,cy0)[0];full=measures(zc,Z[0][check],r,cy0)
    full[2]=max(.86,full[2])
    if np.max(abs(fast-full))>7e-13:raise ArithmeticError(('all ordered feet audit',fast.tolist(),full.tolist()))
    S,I=scan(Z);old=S.max(0);first=old.copy();layers=[];trials=[];found=[set() for t in tm]
    print('COMPLETE SEVENTEENTH ACTUAL PARENT, ALL TRIAL GRIDS',len(times),len(tm),len(sites),old.tolist(),flush=True)
    path=Path(output)/'coupled-metric-and-both-fundamental-forms-on-the-seventeen-layer-fifth-sphere.json'
    def save():
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(dict(parent_layers=17,times=times.tolist(),
          audit_times=tm.tolist(),accepted_world_layers=layers,phase_peaks=S.tolist(),first=first.tolist(),
          peak=old.tolist(),trials=trials),separators=(',',':')));tmp.replace(path)
    def merit(z):return .8*z[0]+.5*z[1]+.38*z[2]+2.4*z[3]
    save()
    for step in range(7):
        cols=[];starts=[0]
        for j,t in enumerate(times):
            k=np.searchsorted(tm,t);z,a=Z[k],I[k];ds=[]
            if j:
                # Add separate full affine metric loads at old high-spectrum points.
                for width in (.82,1.6,2.55):
                    raw=make_rows(z,a,field,r,False,width)
                    gs=[x for x in raw if x['kind']=='gram']
                    fs=[x for x in raw if x['kind']=='focal']
                    ds.extend([[x] for x in gs+fs])
                i=int(np.argmin(abs(sites-np.asarray(a['where']['material'])).sum(1)))
                ds+=slab_family(z,a,field,r,False,i)
                # Off-knot focal and Gram maxima can seed either neighboring time's smooth controls.
                for k2 in (max(k-1,0),min(k+1,len(tm)-1)):
                    if k2==k:continue
                    raw=make_rows(Z[k2],I[k2],field,r,False,1.9)
                    ds.extend([[x] for x in raw if x['kind'] in ('gram','focal')])
            ds=[scale_rows(v,float(Fraction(49,100)/max(Fraction(49,100),cap_lip(v)))) for v in ds]
            cols.append(ds);starts.append(starts[-1]+len(ds))
        nv=starts[-1];R=[];C=[];D=[];rhs=[];h=2e-5
        for k,t in enumerate(tm):
            z=Z[k];a=I[k];ci=int(np.argmin(abs(sites-np.asarray(a['where']['material'])).sum(1)))
            ids=set(found[k]);ids.add(ci)
            for name in ('focal','dscore','gram_error'):ids.update(np.argsort(-a[name])[:20].tolist())
            ix=np.array(sorted(ids));en=a['endpoint'][ix];sub=np.unique(np.r_[ix,en%len(z),ci])
            at=np.searchsorted(sub,ix);target=np.searchsorted(sub,en%len(z))+len(sub)*(en>=len(z))
            z0=Z[0][sub];q=z[sub];sg=np.sign(((a['space'][en]-z[ix,0])*a['N'][ix]).sum(1))
            arg=(a,at,target,sg,cylinder(float(t),sites[[ci]]),[int(np.searchsorted(sub,ci))],r)
            base=active_signature(q,z0,*arg);tags=np.repeat([0,1,2,3],[2*len(ix),2*len(ix),len(ix),1])
            start=len(rhs);ii=np.arange(start,start+len(base));R.extend(ii);C.extend(nv+tags);D.extend([-1.]*len(base));rhs.extend(-base)
            for j,w in weights(t):
                for m,row in enumerate(cols[j]):
                    dz=displacement(q,row)
                    if not np.any(dz):continue
                    col=w*(active_signature(q+h*dz,z0,*arg)-active_signature(q-h*dz,z0,*arg))/(2*h)
                    nz=np.flatnonzero(col);R.extend(start+nz);C.extend([starts[j]+m]*len(nz));D.extend(col[nz])
        for j,ds in enumerate(cols):
            R.extend([len(rhs)]*len(ds));C.extend(range(starts[j],starts[j+1]));D.extend([1.]*len(ds));rhs.append(1.)
        mat=csr_matrix((D,(R,C)),shape=(len(rhs),nv+4))
        lp=linprog(np.r_[np.full(nv,2e-9),.8,.5,.38,2.4],A_ub=mat,b_ub=rhs,
          bounds=[(0,1)]*nv+[(0,old[0]+.0003),(0,old[1]+.0003),(0,old[2]+.0003),(0,old[3]+.000005)],method='highs')
        if not lp.success:trials.append(dict(step=step,solver=lp.message));save();break
        bank=[[rr for i,rows in enumerate(ds) if lp.x[starts[j]+i]>1e-12 for rr in scale_rows(rows,min(1.,lp.x[starts[j]+i]))] for j,ds in enumerate(cols)]
        if max(map(cap_lip,bank))>=Fraction(3,4):raise ArithmeticError('global ambient Lipschitz budget')
        move=[sum(w*displacement(z,bank[j]) for j,w in weights(t)) for t,z in zip(tm,Z)]
        take=False
        for g in (1.,.5,.25,.125,.0625):
            proposed=[z+g*v for z,v in zip(Z,move)]
            SS,II=scan(proposed);peak=SS.max(0)
            trials.append(dict(step=step,gain=g,peak=peak.tolist(),worst_times=tm[np.argmax(SS,axis=0)].tolist()))
            for k,a in enumerate(II):
                for name in ('focal','dscore','gram_error'):
                    found[k].update(np.argsort(-a[name])[:3].tolist())
            if merit(peak)<merit(old)-2e-7 and np.all(peak<=old+np.array([.00032,.00032,.00032,.000006])):
                layers.append(dict(times=times.tolist(),gain=g,knots=bank));Z,S,I,old=proposed,SS,II,peak;take=True
                print('ATTAINED ALL-TRIAL-NET PARENT',len(layers),peak.tolist(),tm[np.argmax(SS,axis=0)].tolist(),flush=True);break
        save()
        if not take and step>=1:break
    # Displaced knots, fresh angular and time offsets are an additional final check.
    ny,nu=31,73;y,u=np.meshgrid(np.unique(np.r_[.0008,.003,.014,.055,.107,.43,.63,.966,.9981,
       (np.arange(ny)+.576)/ny]),(np.arange(nu)+.497)/nu,indexing='ij')
    q=np.vstack((np.c_[y.ravel(),u.ravel()],[1.,0.]));z0=restore(0.,q);VV=[]
    for t in np.unique(np.r_[np.linspace(0,1,21),(times[:-1]+times[1:])/2]):
        z=restore(t,q)
        for a in layers:z=interpolate_layer(z,t,times,a)
        val=fast_contact(z,z0,r,cylinder(float(t),q))[0];VV.append([float(t),*val.tolist()])
    (path.parent/'fresh-time-and-material-peak-of-the-seventeenth-sphere-continuation.json').write_text(json.dumps(dict(sites=q.tolist(),values=VV)))
    print('INDEPENDENT LITERAL FULL WORLD',np.asarray(VV)[:,1:].max(0).tolist(),flush=True)

PHASE_CENTERS=np.array([.032,.094,.19,.345,.51,.675,.82,.927,.973])
PHASE_WIDTHS=np.array([.028,.079,.148,.213,.24,.23,.169,.067,.024])

def disk_modes(q):
    y,u=q.T;c=PHASE_CENTERS;w=PHASE_WIDTHS
    d=(y[:,None]-c)/w;s=np.maximum(0,1-d*d)
    R=s**3;R1=-6*d*s**2/w;R2=(-6*s**2+24*d*d*s)/w**2
    a=[np.ones(len(q))];au=[np.zeros(len(q))];auu=[np.zeros(len(q))]
    for j in range(1,5):
        k=2*np.pi*j;si=np.sin(k*u);co=np.cos(k*u);a.extend((co,si));au.extend((-k*si,k*co));auu.extend((-k*k*co,-k*k*si))
    a,au,auu=[np.stack(v,axis=1) for v in (a,au,auu)]
    tensor=lambda rr,ss:(rr[:,:,None]*ss[:,None,:]).reshape(len(q),-1)
    return np.array([tensor(rr,ss) for rr,ss in ((R,a),(R1,a),(R,au),(R2,a),(R1,au),(R,auu))])

def map_identity(q):
    z=np.zeros((len(q),6,2));z[:,0]=q;z[:,1:3]=np.eye(2);return z

def pullback(w,d):
    z=w.copy();J=d[:,1:3];z[:,1:3]=J@w[:,1:3]
    for out,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
        a,b=J[:,i],J[:,j]
        coef=np.c_[a[:,0]*b[:,0],a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,1]*b[:,1]]
        z[:,out]=np.einsum('ni,nic->nc',coef,w[:,3:])+np.einsum('ni,nic->nc',d[:,out],w[:,1:3])
    return z

def positive_disk_map(q,coef):
    z=map_identity(q)
    for at in range(2):
        h=map_identity(z[:,0]);h[:,:,at]+=(disk_modes(z[:,0])@coef[at]).T
        z=pullback(h,z)
    z[:,0,1]%=1.
    if np.any(z[:,0,0]<0) or np.any(z[:,0,0]>1):raise ValueError('map left raw material disk')
    return z

def chart_lower_bounds(c):
    # All stored coefficients are binary64. Rational upward bounds 2 / width and 7 k
    # exceed both analytic derivative suprema. Only a shear's own derivative matters.
    norms=[]
    rad=[Fraction.from_float(float(w)) for w in PHASE_WIDTHS];freq=[0,1,1,2,2,3,3,4,4]
    for j in range(2):
        x=np.array(c[j]).reshape(9,9)
        norms.append(sum(abs(Fraction.from_float(float(x[a,b])))*(2/rad[a] if not j else 7*freq[b]) for a in range(9) for b in range(9)))
    return [1-v for v in norms]

def material_gram_rows(z,z0,ix,q,make_grad=True):
    T=z[ix,1:3];t0=z0[ix,1:3];G=T@T.swapaxes(1,2);G0=t0@t0.swapaxes(1,2)
    h=np.linalg.inv(np.linalg.cholesky(G0));ev,V=np.linalg.eigh(h@G@h.swapaxes(1,2));V=h.swapaxes(1,2)@V
    if make_grad:
        b=disk_modes(q[ix]);n=len(ix);bb=np.empty((n,2,3,2,81))
        for j in range(2):
            for k in range(2):
                index=3 if k+j==0 else 5 if k+j==2 else 4
                bb[:,k,:,j,:]=z[ix,index,:,None]*b[0,:,None,:]+T[:,j,:,None]*b[k+1,:,None,:]
        bb=bb.reshape(n,2,3,162)
    rows=[];real=[]
    for k,sg in ((0,-1),(1,1)):
        v=V[:,:,k];tv=np.einsum('ni,nic->nc',v,T)
        if make_grad:
            d=2*sg*np.einsum('nc,ni,nicp->np',tv,v,bb)
        else:d=None
        rows.append(d);real.append(sg*(ev[:,k]-1))
    return np.concatenate(real),np.concatenate(rows) if make_grad else None

def coupled_membrane_material(registered,cylinder,r,field,output,paths):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix,eye,hstack,vstack
    body=[json.loads(p.read_text()) for p in paths]
    if [len(q['accepted_world_layers']) for q in body[:4]] != [4,5,6,2]:raise ValueError('seventeen physical layers missing')
    frozen={}
    def restore(t,q):
        key=(float(t),id(q))
        if key in frozen and frozen[key][0] is q:return frozen[key][1]
        z=registered(float(t),q)
        for b in body:
            for a in b['accepted_world_layers']:z=interpolate_layer(z,t,b['times'],a)
        if any(q is p for p in saved_lattices):frozen[key]=(q,z)
        return z
    saved_lattices=[]
    previous=body[-1];ps=np.asarray(previous['phase_peaks']);told=np.asarray(previous['audit_times'])
    times=np.unique(np.r_[np.linspace(0,1,9),told[np.argsort(ps,axis=0)[-2:].ravel()]])
    def lattice(n,m,a,b):
        y,u=np.meshgrid(np.unique(np.r_[.001,.009,.023,.036,.11,.423,.56,.785,.967,.998,(np.arange(n)+a)/n]),(np.arange(m)+b)/m,indexing='ij')
        return np.vstack((np.c_[y.ravel(),u.ravel()],[1.,0.]))
    work=np.unique(np.vstack((lattice(13,31,.371,.617),lattice(19,37,.557,.279))),axis=0)
    saved_lattices.append(work)
    bank=[];history=[]
    def clock(t):
        j=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2);x=(t-times[j])/(times[j+1]-times[j]);return int(j),x
    def field_value(t,q,stack,chart=True):
        j,x=clock(t)
        if t==0 or not stack:return restore(t,q)
        if not chart:
            z=restore(t,q)
            for a in stack:z=interpolate_layer(z,t,times,a['world'])
            return z
        d=map_identity(q)
        if chart:
            for a in reversed(stack):
                c=(1-x)*np.asarray(a['chart'][j])+x*np.asarray(a['chart'][j+1])
                e=positive_disk_map(d[:,0],c);d=pullback(e,d)
        z=restore(t,d[:,0]);z=pullback(z,d) if chart else z
        for a in stack:
            z=interpolate_layer(z,t,times,a['world'])
        return z
    def state(t,q,stack):
        raw=field_value(t,q,stack,False)
        z=raw if not stack else field_value(t,q,stack)
        return z,raw
    def price(z,raw,z0,t,q):
        v,info=fast_contact(raw,raw0,r,cylinder(float(t),q))
        sig=material_gram_rows(z,z0,np.arange(len(q)),q,False)[0].reshape(2,-1).max(0)
        return np.r_[sig.max(),v[1:]],info,sig
    # The physical addresses used for focals and both feet stay fixed under material relabeling.
    audit_q=np.array([[.41313,.21777],[.61871,.73663],[.23173,.50819]])
    audit_t=.371;ac=np.cos(np.arange(162)*.737).reshape(2,81);ac/=np.linalg.norm(ac)
    az=restore(audit_t,audit_q);az0=restore(0.,audit_q);ids=np.arange(len(audit_q))
    value,J=material_gram_rows(az,az0,ids,audit_q)
    def exact_shift(h):
        d=positive_disk_map(audit_q,h*ac);w=pullback(restore(audit_t,d[:,0]),d)
        return material_gram_rows(w,az0,ids,audit_q,False)[0]
    h=3.e-6;d=(exact_shift(h)-exact_shift(-h))/(2*h);analytic=J@ac.ravel()
    err=np.max(abs(d-analytic)/(1+abs(analytic)))
    if err>3e-5:raise ArithmeticError(('physical first and second jets under both shears',err))
    print('ACTUAL FIFTH-SURFACE TWO-SHEAR LOAD',err,flush=True)
    raw0=restore(0.,work);z0=raw0
    pairs=[state(t,work,bank) for t in times];score=[price(*zz,z0,t,work) for zz,t in zip(pairs,times)]
    before=np.stack([p[0] for p in score]).max(0)
    def save():
        path=Path(output)/'new-joint-physical-and-positive-shear-movie-of-the-complete-fifth-sphere.json'
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(dict(times=times.tolist(),physical_parent=len(previous['accepted_world_layers']),
          bank=bank,peak=before.tolist(),history=history),separators=(',',':')));tmp.replace(path)
    save();print('TRUE PARENT OF JOINT TWO-SHEAR AND SPATIAL CHANGE',len(previous['accepted_world_layers']),times.tolist(),before.tolist(),flush=True)
    for step in range(6):
        starts=[0];packs=[];groups=[];rhs=[]
        for j,(t,(z,raw),(v,a,sig)) in enumerate(zip(times,pairs,score)):
            ix=np.argsort(-sig)[:32];ids=np.unique(np.r_[ix,np.argsort(-sig)[32:90:3]])
            vv,J=material_gram_rows(z,z0,ids,work)
            dirs=[]
            if j:
                for wid in (.9,1.55):
                    if step:
                        # Registered positions and tangents can differ from the raw ones after a shear.
                        for i in ids[:10]:
                            x=z[i,0];rad=min(wid*r,.86*(x[2]-field.H))
                            if rad<.06*r:continue
                            T=z[i,1:3];G=T@T.T;H=z0[i,1:3]@z0[i,1:3].T
                            A=np.linalg.solve(G,T);L=.5*A.T@(H-G)@A
                            dirs.append([dict(kind='gram',center=x.tolist(),normal=[0.,0.,1.],radius=float(rad),
                                shift=[0.]*3,quadratic=np.zeros((3,3)).tolist(),linear=L.tolist(),site=int(i))])
                    rows=make_rows(raw,a,field,r,False,wid);dirs.extend([[row] for row in rows if row['kind'] in ('gram','focal')])
            dirs=[scale_rows(v,float(Fraction(1,3)/max(Fraction(1,3),cap_lip(v)))) for v in dirs]
            p=len(dirs);nc=162 if j else 0;cols=nc+p;g=[];f=[];ee=2e-5
            for d in dirs:
                dz=displacement(z[ids],d);zi=z[ids];zi0=z0[ids];subset=np.arange(len(ids))
                up=material_gram_rows(zi+ee*dz,zi0,subset,work[ids],False)[0];dn=material_gram_rows(zi-ee*dz,zi0,subset,work[ids],False)[0]
                g.append((up-dn)/(2*ee))
            M=np.hstack((J if j else np.empty((len(vv),0)),np.array(g).T if g else np.empty((len(vv),0))))
            groups.append((j,M,np.zeros(len(vv),int)));rhs.extend(-vv)
            ci=int(np.argmin(abs(work-np.asarray(a['where']['material'])).sum(1)))
            ic=np.unique(np.r_[ci,np.argsort(-a['focal'])[:15],np.argsort(-a['dscore'])[:15]])
            en=a['endpoint'][ic];sub=np.unique(np.r_[ic,en%len(raw)]);idx=np.searchsorted(sub,ic)
            sg=np.sign(((a['space'][en]-raw[ic,0])*a['N'][ic]).sum(1))
            args=(a,idx,np.searchsorted(sub,en%len(raw))+len(sub)*(en>=len(raw)),sg,
                cylinder(float(t),work[[ci]]),[int(np.searchsorted(sub,ci))],r)
            short=raw[sub];short0=raw0[sub]
            geom=lambda zz:active_signature(zz,short0,*args)[2*len(ic):]
            ff=geom(short)
            for d in dirs:
                dz=displacement(short,d);f.append((geom(short+ee*dz)-geom(short-ee*dz))/(2*ee))
            MF=np.hstack((np.zeros((len(ff),nc)),np.array(f).T if f else np.empty((len(ff),0))))
            groups.append((j,MF,np.repeat([1,2,3],[2*len(ic),len(ic),1])));rhs.extend(-ff)
            packs.append((nc,dirs));starts.append(starts[-1]+cols)
        nv=starts[-1];row=[];col=[];dat=[];i=0
        for j,M,tags in groups:
            ii,jj=np.nonzero(M);row.extend(i+ii);col.extend(starts[j]+jj);dat.extend(M[ii,jj])
            row.extend(np.arange(i,i+len(tags)));col.extend(nv+tags);dat.extend([-1.]*len(tags));i+=len(tags)
        bounds=[]
        for j,(nc,dirs) in enumerate(packs):
            bounds.extend([(-.012,.012)]*nc+[(0,1)]*len(dirs))
            row.extend([i]*len(dirs));col.extend(range(starts[j]+nc,starts[j+1]));dat.extend([1.]*len(dirs));rhs.append(1.);i+=1
        X=csr_matrix((dat,(row,col)),shape=(i,nv+4));I=eye(nv);Z=csr_matrix((nv,4))
        MM=vstack((hstack((X,csr_matrix((i,nv)))),hstack((I,Z,-I)),hstack((-I,Z,-I)))).tocsr()
        ep=[(0,before[0]+.001),(0,before[1]+.0005),(0,before[2]+.0005),(0,before[3]+.00005)]
        lp=linprog(np.r_[np.zeros(nv),1.,.8,.5,2.5,np.full(nv,.0015)],A_ub=MM,b_ub=np.r_[rhs,np.zeros(2*nv)],
                   bounds=bounds+ep+[(0,None)]*nv,method='highs')
        if not lp.success:history.append(dict(solver=lp.message));save();break
        dc=[np.zeros((2,81)) if not nc else lp.x[starts[j]:starts[j]+nc].reshape(2,81) for j,(nc,dirs) in enumerate(packs)]
        wr=[[v for i,d in enumerate(ds) if lp.x[starts[j]+nc+i]>1e-11 for v in scale_rows(d,lp.x[starts[j]+nc+i])] for j,(nc,ds) in enumerate(packs)]
        if max(map(cap_lip,wr))>=Fraction(3,4):raise ArithmeticError('ambient physical correction loses the old diffeomorphism bound')
        yes=False;w=np.array([1.,.8,.5,2.5])
        for k in range(9):
            gain=2.**-k;c=[gain*z for z in dc]
            if min(min(chart_lower_bounds(zz)) for zz in c)<=Fraction(1,10):continue
            a=dict(chart=[z.tolist() for z in c],world=dict(times=times.tolist(),gain=gain,knots=wr))
            trial=bank+[a];new=[state(t,work,trial) for t in times]
            scores=[price(*z,z0,t,work) for z,t in zip(new,times)]
            val=np.stack([v[0] for v in scores]).max(0);history.append(dict(step=step,gain=gain,peak=val.tolist()))
            if w@val>=w@before-1.e-6 or np.any(val>before+np.array([.001,.00051,.00051,.00006])):continue
            pairs,score,before,bank=new,scores,val,trial;save();yes=True
            print('ATTAINED WHOLE-SURFACE SHEAR AND PHYSICAL LAYER',len(bank),val.tolist(),float(min(min(chart_lower_bounds(zz)) for zz in c)),flush=True);break
        save()
        if not yes:break
    test=lattice(27,61,.851,.329);saved_lattices.append(test);raw0=restore(0.,test);z0=raw0
    actual=[]
    for t in np.unique(np.r_[times,(times[:-1]+times[1:])/2,np.linspace(0,1,23)]):
        z,raw=state(t,test,bank);v,info,sig=price(z,raw,z0,t,test)
        extra=fast_contact(z,z0,r,cylinder(float(t),test))[0]
        actual.append([float(t),*v.tolist(),*extra[1:].tolist()])
    (Path(output)/'fresh-fifth-sphere-registered-spectrum-and-two-separate-physical-contact-nets.json').write_text(json.dumps(actual))
    print('INDEPENDENT FULL POSITIONS, REGISTERED GRAM AND BOTH GEOMETRY NETS',np.array(actual)[:,1:].max(0).tolist(),flush=True)

def shell_turn_jet(z,row):
    ans=np.zeros_like(z);center=np.asarray(row['center']);radius=float(row['radius'])
    d=z[:,0]-center;active=np.einsum('ni,ni->n',d,d)<radius**2
    if not np.any(active):return ans
    v=z[active];d=d[active];g=np.asarray(row['angle_gradient'])
    delta=np.asarray(row['inward_shift']);axis=np.array(row['axis'],float);axis/=np.linalg.norm(axis);a=np.cross(axis,np.eye(3)).T
    a2=a@a;mix=row['mixture'];s=1-(d*d).sum(1)/radius**2;theta=d@g
    ds=-8*s[:,None]**3*d/radius**2
    hs=48*s[:,None,None]**2*d[:,:,None]*d[:,None,:]/radius**4-8*s[:,None,None]**3*np.eye(3)/radius**2
    dt=np.broadcast_to(g,d.shape)
    si=np.sin(theta)[:,None,None];co=np.cos(theta)[:,None,None]
    rot=si*a+2*np.sin(theta/2)[:,None,None]**2*a2
    rot1=co*a+si*a2;rot2=-si*a+co*a2
    x=v[:,0]-delta
    rx=np.einsum('nij,nj->ni',rot1,x);rx2=np.einsum('nij,nj->ni',rot2,x)
    out=np.einsum('nij,nkj->nki',rot,v);out[:,0]=np.einsum('nij,nj->ni',rot,x)-delta
    dtheta=np.einsum('nj,nkj->nk',dt,v[:,1:3])
    out[:,1:3]+=dtheta[:,:,None]*rx[:,None]
    rt=np.einsum('nij,nkj->nki',rot1,v[:,1:3])
    for k,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
        d2=np.einsum('ni,ni->n',dt,v[:,k])
        out[:,k]+=rt[:,i]*dtheta[:,j,None]+rt[:,j]*dtheta[:,i,None]+rx2*(dtheta[:,i]*dtheta[:,j])[:,None]+rx*d2[:,None]
    weighted=s[:,None,None]**4*out
    cut1=np.einsum('nj,nkj->nk',ds,v[:,1:3]);weighted[:,1:3]+=cut1[:,:,None]*out[:,None,0]
    for k,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
        cut2=np.einsum('ni,ni->n',ds,v[:,k])+np.einsum('ni,nij,nj->n',v[:,1+i],hs,v[:,1+j])
        weighted[:,k]+=cut2[:,None]*out[:,0]+cut1[:,i,None]*out[:,1+j]+cut1[:,j,None]*out[:,1+i]
    ans[active]=mix*weighted
    return ans

def shell_lip(row):
    q=Fraction.from_float
    norm=lambda x:sum(abs(q(float(v))) for v in x)
    rad=q(float(row['radius']));center=[q(float(x))-q(float(y)) for x,y in zip(row['center'],row['inward_shift'])]
    return q(float(row['mixture']))*(2*norm(row['inward_shift'])/rad+(4*rad+3*sum(map(abs,center)))*norm(row['angle_gradient']))

def shell_directions(z0,Z,Inf,field,r,step):
    dirs=[];orig=z0[:,1:3]
    for kind,j in sorted(((Inf[k]['gram_error'].max(),k) for k in range(1,len(Z))),reverse=True)[:6]:
        z=Z[j];used=[]
        for i in np.argsort(-Inf[j]['gram_error']):
            x=z0[i,0];rho=np.linalg.norm(x);wid=min((.85+step*.22)*r,.88*(x[2]-field.H))
            if wid<.012*r or rho<.01 or any(np.linalg.norm(x-y)<.4*wid for y in used):continue
            inner=float(field.L[0])-1e-5
            cp=x*(min(rho,inner-1.01*wid)/rho);delta=x-cp
            qq=Fraction.from_float
            cc=[qq(float(v))-qq(float(d)) for v,d in zip(x,delta)]
            if inner<=wid or sum(k*k for k in cc)>(qq(inner)-qq(float(wid)))**2:raise ValueError('initial comparison ball')
            T=orig[i];P=np.eye(3)-np.outer(x,x)/rho**2
            G=T@T.T;K=T@P@T.T;tar=z[i,1:3]@z[i,1:3].T
            if np.linalg.eigvalsh(K)[0]<1e-8*np.linalg.eigvalsh(K)[-1]:continue
            L=.5*P@T.T@np.linalg.solve(K,(tar-G)@np.linalg.solve(G,T))
            a,s,b=np.linalg.svd(L,full_matrices=False);rows=[]
            for k in range(2):
                if s[k]<1e-12:continue
                ax=np.cross(x,a[:,k]);ax/=np.linalg.norm(ax)
                rows.append(dict(kind='shell-turn',center=x.tolist(),radius=float(wid),axis=ax.tolist(),
                    angle_gradient=(2*s[k]*b[k]/np.linalg.norm(cp)).tolist(),mixture=.5,site=int(i),inward_shift=delta.tolist()))
            if rows:
                dirs.append(scale_rows(rows,float(Fraction(9,20)/max(Fraction(9,20),cap_lip(rows)))))
                used.append(x)
            if len(used)>=8:break
    return dirs

def move_reference_ball(registered,cylinder,r,field,output,paths,rejected):
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    bodies=[json.loads(p.read_text()) for p in paths];prior=json.loads(rejected.read_text())
    if prior['bank']:raise ValueError('a nonempty attained material map requires its actual coordinate reconstruction')
    print('RETURNED TWO-SHEAR TRIALS AND FINITE PRICES',prior['history'],flush=True)
    if [len(b['accepted_world_layers']) for b in bodies]!=[4,5,6,2,5]:raise ValueError('wrong actual initial movie')
    independent=json.loads((paths[-1].parent/'fresh-time-and-material-peak-of-the-seventeenth-sphere-continuation.json').read_text())
    iv=np.array(independent['values']);base=np.asarray(independent['sites'])
    d0=np.asarray(json.loads((rejected.parent/'fresh-fifth-sphere-registered-spectrum-and-two-separate-physical-contact-nets.json').read_text()))
    t0=np.asarray(prior['times']);t1=iv[np.argsort(iv[:,1:],axis=0)[-2:].ravel(),0];t2=d0[np.argmax(d0[:,1:5],axis=0),0]
    ts=np.unique(np.r_[t0,t1,t2]);tw=np.unique(np.r_[ts,(ts[1::2]+ts[:-1:2][:len(ts[1::2])])/2])
    def grid(n,m,a,b):
        y,u=np.meshgrid(np.unique(np.r_[.0006,.002,.013,.028,.07,.124,.415,.624,.801,.976,.997,(np.arange(n)+a)/n]),(np.arange(m)+b)/m,indexing='ij')
        return np.vstack((np.c_[y.ravel(),u.ravel()],[1.,0.]))
    work=np.unique(np.vstack((base,grid(21,57,.759,.323))),axis=0)
    def restored(t,q):
        z=registered(float(t),q)
        for b in bodies:
            for a in b['accepted_world_layers']:z=interpolate_layer(z,t,b['times'],a)
        return z
    layers=[];events=[];path=Path(output)/'a-genuinely-variable-initial-ball-and-the-entire-fifth-sphere-movie.json'
    def weights(t):
        j=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2));a=(t-ts[j])/(ts[j+1]-ts[j])
        return [(k,float(b)) for k,b in ((j,1-a),(j+1,a)) if b>0]
    def scan(Z,tt,q):return zip(*[fast_contact(z,Z[0],r,cylinder(float(t),q)) for z,t in zip(Z,tt)])
    Z=[restored(t,work) for t in tw];SS,Info=scan(Z,tw,work);SS=np.array(SS);peak=SS.max(0);start=peak.copy()
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(dict(times=ts.tolist(),tests=tw.tolist(),previous_joint_history=prior['history'],
           accepted_world_layers=layers,initial_and_all_times=True,initial_peak=start.tolist(),peak=peak.tolist(),records=events),separators=(',',':')));tmp.replace(path)
    save()
    # Check both spatial derivatives of a finite radius-preserving rotation, on a known quadratic physical patch.
    probe=dict(kind='shell-turn',axis=[.41,-.3,.87],inward_shift=[.04,-.02,.013],angle_gradient=[.31,.14,-.23],center=[.21,-.08,.4],radius=.37,mixture=.5)
    def quadratic(y,u):
        x=np.asarray(probe['center'])+np.array([.08+y,.035+u,-.041+.17*y*y+.4*y*u+.21*u*u])
        return np.array([x,[1.,0.,.34*y+.4*u],[0.,1.,.4*y+.42*u],[0.,0.,.34],[0.,0.,.4],[0.,0.,.42]])[None]
    J=shell_turn_jet(quadratic(0.,0.),probe)[0];h=1e-5;errors=[]
    for d in range(2):
        p=[0.,0.];p[d]=h;plus=shell_turn_jet(quadratic(*p),probe)[0];p[d]=-h;neg=shell_turn_jet(quadratic(*p),probe)[0]
        for k,target in enumerate(([1,3,4],[2,4,5])[d]):errors.append(np.max(abs((plus[k]-neg[k])/(2*h)-J[target])))
    if max(errors)>2.e-7:raise ArithmeticError(('initial displacement two-jet',errors))
    print('COMPLETE FIFTH INITIAL METRIC LABILE, PREVIOUS PHYSICAL PEAKS',len(tw),len(work),peak.tolist(),max(errors),flush=True)
    hot=[set() for t in tw]
    for step in range(6):
        i0=[int(np.searchsorted(tw,t)) for t in ts]
        dirs=[shell_directions(Z[0],[Z[k] for k in i0],[Info[k] for k in i0],field,r,step)]
        if not dirs[0]:raise ArithmeticError('no nondegenerate initial spherical tangent columns')
        for j,k in enumerate(i0[1:],1):
            ds=[]
            for width in (.72+step*.12,1.52,2.25):
                ds.extend([[d] for d in make_rows(Z[k],Info[k],field,r,False,width)])
            ci=int(np.argmin(abs(work-np.asarray(Info[k]['where']['material'])).sum(1)))
            ds+=slab_family(Z[k],Info[k],field,r,False,ci)
            dirs.append([scale_rows(v,float(Fraction(9,20)/max(Fraction(9,20),cap_lip(v)))) for v in ds])
        starts=np.r_[0,np.cumsum(list(map(len,dirs)))];nv=int(starts[-1]);R=[];C=[];D=[];rhs=[];e=1e-5
        for k,t in enumerate(tw):
            a=Info[k];ci=int(np.argmin(abs(work-np.asarray(a['where']['material'])).sum(1)))
            ix=set(hot[k]);ix.add(ci)
            for name in ('gram_error','focal','dscore'):ix.update(np.argsort(-a[name])[:28])
            ix=np.array(sorted(ix));en=a['endpoint'][ix];sub=np.unique(np.r_[ix,en%len(work),ci]);ii=np.searchsorted(sub,ix)
            sg=np.sign(((a['space'][en]-Z[k][ix,0])*a['N'][ix]).sum(1))
            args=(a,ii,np.searchsorted(sub,en%len(work))+len(sub)*(en>=len(work)),sg,cylinder(float(t),work[[ci]]),[int(np.searchsorted(sub,ci))],r)
            z=Z[k][sub];z0=Z[0][sub];base=active_signature(z,z0,*args);tags=np.repeat([0,1,2,3],[2*len(ix),2*len(ix),len(ix),1])
            rows=len(rhs)+np.arange(len(base));rhs.extend(-base);R.extend(rows);C.extend(nv+tags);D.extend([-1.]*len(rows))
            for j,b in dict([(0,0.),*weights(t)]).items():
                for u,d in enumerate(dirs[j]):
                    dz=b*displacement(z,d) if b else 0.;dz0=displacement(z0,d) if j==0 else 0.
                    diff=(active_signature(z+e*dz,z0+e*dz0,*args)-active_signature(z-e*dz,z0-e*dz0,*args))/(2*e)
                    nz=np.flatnonzero(diff);R.extend(rows[nz]);C.extend([int(starts[j])+u]*len(nz));D.extend(diff[nz])
        for j,ds in enumerate(dirs):
            R.extend([len(rhs)]*len(ds));C.extend(range(starts[j],starts[j+1]));D.extend([1.]*len(ds));rhs.append(.98)
        mat=csr_matrix((D,(R,C)),shape=(len(rhs),nv+4))
        w=np.array([1.,.7,.45,2.3])
        lp=linprog(np.r_[np.full(nv,.00006),w],A_ub=mat,b_ub=rhs,bounds=[(0,1)]*nv+[(0,float(v+s)) for v,s in zip(peak,(.00055,.0005,.0005,.00003))],method='highs')
        if not lp.success:events.append(dict(solver=lp.message));save();print('FULL FREE INITIAL CONE',lp.message,flush=True);break
        groups=[[x for i,d in enumerate(ds) if lp.x[starts[j]+i]>1e-12 for x in scale_rows(d,float(lp.x[starts[j]+i]))] for j,ds in enumerate(dirs)]
        if sum(Fraction.from_float(float(a['mixture'])) for a in groups[0])>1 or max(map(cap_lip,groups))>=Fraction(3,4):raise ArithmeticError('convex initial ball or physical invertibility')
        shift=[sum(v*displacement(z,groups[j]) for j,v in weights(t)) for t,z in zip(tw,Z)];take=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            trial=[z+h*d for z,d in zip(Z,shift)];S2,I2=scan(trial,tw,work);S2=np.array(S2);p=S2.max(0)
            events.append(dict(step=step,h=h,peak=p.tolist(),initial_world=float(np.max(np.linalg.norm(h*shift[0][:,0],axis=1)))))
            for k,a in enumerate(I2):
                for nm in ('gram_error','focal','dscore'):hot[k].update(np.argsort(-a[nm])[:5].tolist())
            if w@p>=w@peak-8e-7 or np.any(p>peak+np.array([.0006,.00055,.00055,.000034])):continue
            layers.append(dict(times=ts.tolist(),knots=groups,gain=h));Z,SS,Info,peak=trial,S2,I2,p;take=True
            print('ACTUAL CHANGED INITIAL SPHERE AND WHOLE NEW METRIC',len(layers),p.tolist(),events[-1]['initial_world'],flush=True);save();break
        save()
        if not take and step>0:break
    test=grid(31,71,.891,.691);ts2=np.unique(np.r_[tw,(tw[:-1]+tw[1:])/2,.1739,.5971,.916]);zz=[]
    for t in ts2:
        z=restored(t,test)
        for a in layers:z=interpolate_layer(z,t,ts,a)
        zz.append(z)
    vv,_=scan(zz,ts2,test);v=np.array(vv);np.savez_compressed(path.parent/'fresh-fixed-initial-pullback-and-two-focal-and-foot-signs.npz',times=ts2,peaks=v)
    print('FRESH FULL GRAM AGAINST THE ATTAINED INITIAL METRIC',v.max(0).tolist(),flush=True)


def install_cylindrical_sleeve(registered,r,output,paths,prior=None):
    """Replace part of both caps and the central cylinder on the same true 28-layer world."""
    from r940_reduce_every_opposite_signed_cap_and_cylinder_contact_of_the_moving_waist_to_two_continuous_planar_distances import planar_tube_bracket
    bodies=[json.loads(p.read_text()) for p in paths]
    if [len(b['accepted_world_layers']) for b in bodies]!=[4,5,6,2,5,6]:raise ValueError('need the attained moving initial pullback')
    def restore(t,q):
        z=registered(float(t),q)
        for b in bodies:
            for a in b['accepted_world_layers']:z=interpolate_layer(z,t,b['times'],a)
        return z
    def grid(n,m,phase):
        yy,uu=np.meshgrid(np.unique(np.r_[.00042,.0022,.0057,.0109,.0271,.053,.086,.114,.155,.31,.419,.613,.981,.997,
                           (np.arange(n)+phase)/n]),(np.arange(m)+phase)/m,indexing='ij')
        return np.vstack((np.c_[yy.ravel(),uu.ravel()],[1.,0.]))
    def prepare(t,q):
        u,idx=np.unique(q[:,1],return_inverse=True)
        rim=restore(t,np.c_[np.zeros(len(u)),u])
        us=np.arange(217)/217;ring=restore(t,np.c_[0.*us,us])
        z=restore(t,q);H=float(ring[:,0,2].mean())
        if H<=0 or np.ptp(ring[:,0,2])>5e-9:raise ValueError(('the protected hard cylinder has changed',H))
        return z,rim[idx],ring,H
    def shape(q,data,param):
        F,rim,ring,H=data
        if param is None:return F,H
        a,b,dh,c=param[:4]
        # For positive interpolation weight the competing straight point belongs to the old cylinder.
        delta=dh*H;v=c*delta/b
        y=q[:,0];x=np.clip((y-a)/(b-a),0.,1.);w=x**3*(10.-15.*x+6.*x*x)
        wy=30*x*x*(1.-x)**2/(b-a);wyy=60*x*(1.-x)*(1.-2*x)/(b-a)**2
        if len(param)>4:
            skew,span=param[4:]
            w+=skew*x**3*(1.-x)**3
            wy+=3*skew*x*x*(1.-x)**2*(1.-2*x)/(b-a)
            wyy+=6*skew*x*(1.-x)*(1.-5*x+5*x*x)/(b-a)**2
            # A global odd axial change first translates the shoulder by the same delta.
            # Its primitive is linear until 3H/4 and constant after H. It decays beyond H+span.
            P=F.copy();z=F[:,0,2];d=abs(z);sg=np.sign(z)
            p=np.clip((d/H-.75)/.25,0.,1.);S=p**3*(10.-15.*p+6.*p*p)
            I=p**4*(2.5-3.*p+p*p);scale=1./.875
            inside=d<H
            f=np.where(inside,scale*(d/H-.25*I),1.)
            fp=np.where(inside,scale*(1.-S)/H,0.)
            fpp=np.where(inside,-scale*30*p*p*(1.-p)**2/(.25*H**2),0.)
            v2=np.clip((d-H-span)/span,0.,1.)
            cut=1.-v2**3*(10.-15.*v2+6.*v2*v2)
            cutp=-30*v2*v2*(1.-v2)**2/span
            cutpp=-60*v2*(1.-v2)*(1.-2*v2)/span**2
            height=z-delta*sg*f*cut
            A=1.-delta*(fp*cut+f*cutp);A2=-delta*sg*(fpp*cut+2*fp*cutp+f*cutpp)
            if delta*scale>=H or np.any(A<=0.) or np.max(abs(height)-abs(z))>1e-12:raise ArithmeticError('odd physical axial map')
            P[:,0,2]=height;P[:,1:3,2]=A[:,None]*F[:,1:3,2]
            for ij,(j,k) in enumerate(((1,1),(1,2),(2,2)),3):
                P[:,ij,2]=A*F[:,ij,2]+A2*F[:,j,2]*F[:,k,2]
            F=P
        C=np.zeros_like(F);C[:,0]=rim[:,0];C[:,0,2]=H-delta+v*y
        C[:,1,2]=v;C[:,2,:2]=rim[:,2,:2];C[:,5,:2]=rim[:,5,:2]
        df=F-C;new=C+w[:,None,None]*df
        new[:,1]+=wy[:,None]*df[:,0]
        new[:,3]+=2*wy[:,None]*df[:,1]+wyy[:,None]*df[:,0]
        new[:,4]+=wy[:,None]*df[:,2]
        new[y>=b]=F[y>=b]
        return new,H-delta
    def gram_and_focal(Z):
        T=Z[:,1:3];gram=T@T.swapaxes(1,2);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        b=np.einsum('nij,nj->ni',Z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        h=np.linalg.inv(np.linalg.cholesky(gram));focal=r*np.max(abs(np.linalg.eigvalsh(h@b@h.swapaxes(1,2))),axis=1)
        return gram,h,focal
    def cylinder_price(q,ring,height):
        vertex=ring[:,0,:2];T=ring[:,2,:2];n=T[:,::-1]*[1.,-1.];n/=np.linalg.norm(n,axis=1)[:,None]
        side=np.sign(np.cross(ring[0,1],ring[0,2])[:2]@n[0]);nq=len(q)
        if side==0:raise ArithmeticError('cap orientation')
        D=np.zeros((*vertex.shape,0))
        def price(stack):
            # The southern test is identical after reflecting both cap and hard cylinder.
            z=stack[:nq];N=np.cross(z[:,1],z[:,2]);N*=side/np.linalg.norm(N,axis=1)[:,None]
            records=[]
            for sign in (-1.,1.):
                Y=z[:,0]+sign*r*N
                lo,hi,*_=planar_tube_bracket(Y[:,:2],vertex,n,np.zeros((len(Y),2,0)),D,D)
                lo+=sign*r;hi+=sign*r;gap=np.maximum.reduce((lo,-hi,np.zeros_like(lo)))
                score=1.-np.hypot(gap,np.maximum(abs(Y[:,2])-height,0.))/(2*r)
                j=int(np.argmax(score));records.append((float(score[j]),dict(material=q[j].tolist(),side=sign)))
            return max(records,key=lambda p:p[0])
        return price
    def eval_local(data,q,param):
        worst=np.zeros(2);where=[None,None];h0=None
        for t,item in data:
            Z,h=shape(q,item,param)
            try:G,inv,f=gram_and_focal(Z)
            except np.linalg.LinAlgError:return [1e12,1e12],[None,None]
            if h0 is None:h0=inv
            e=np.max(abs(np.linalg.eigvalsh(h0@G@h0.swapaxes(1,2))-1.),axis=1)
            for k,val in enumerate((e,f)):
                i=int(np.argmax(val))
                if val[i]>=worst[k]:worst[k]=val[i];where[k]=[t,*q[i].tolist()]
        return worst.tolist(),where
    def all_fees(data,q,param):
        rows=[];where=[];z0=None
        for t,item in data:
            z,h=shape(q,item,param)
            if z0 is None:z0=z
            a,d=fast_contact(z,z0,r,cylinder_price(q,item[2],h));rows.append([t,*a.tolist()])
            where.append(dict(focal=q[np.argmax(d['focal'])].tolist(),ordinary=q[np.argmax(d['dscore'])].tolist(),cylinder=d['where']))
        return rows,where
    parent=bodies[-1];ts=np.unique(np.r_[parent['times'],parent['tests']]);work=grid(21,45,.427)
    if prior:
        previous=json.loads(prior.read_text());chosen=previous['selected_explicit_sleeve']
        row=next(x for x in previous['full'] if x['parameter']==chosen)
        iw=int(np.argmax(np.asarray(row['rows'])[:,3]));t_bad=row['rows'][iw][0]
        data_bad=prepare(t_bad,work);z,h=shape(work,data_bad,chosen)
        p,info=fast_contact(z,z,r,cylinder_price(work,data_bad[2],h))
        ii=int(np.argmax(info['dscore']));jj=int(info['endpoint'][ii]);q1=work[ii];q2=work[jj%len(work)]
        if abs(p[2]-row['rows'][iw][3])>3e-8:raise ArithmeticError(('saved ordered pair did not replay',p,row['rows'][iw]))
        print('REPLAY OF THE FAILED REAL SLEEVE PAIR',t_bad,q1,q2,'opposite',jj>=len(work),
              'world chord',np.linalg.norm(info['space'][jj]-z[ii,0]),'ratio',p[2],flush=True)
        hot=[]
        for q0 in [q1,q2,*[w['ordinary'] for w in row['where']],*[w['focal'] for w in row['where']]]:
            yy,uu=np.meshgrid(np.clip(q0[0]+np.r_[-.004,-.001,0.,.001,.004],0.0001,.9999),
                              np.mod(q0[1]+np.r_[-.004,0.,.004],1.),indexing='ij')
            hot.extend(zip(yy.ravel(),uu.ravel()))
        yv,uv=np.meshgrid(np.linspace(.00018,.039,49),np.arange(31)/31+.00033,indexing='ij')
        work=np.unique(np.vstack([work,np.array(hot),np.c_[yv.ravel(),uv.ravel()]]),axis=0)
    data=[(float(t),prepare(t,work)) for t in ts];ref=data[0][1][2];g0=np.sum(ref[:,2]**2,axis=1)
    speed_error=max(float(np.max(abs(np.sum(a[2][:,2]**2,axis=1)/g0-1))) for _,a in data)
    hspread=np.ptp([a[3] for _,a in data]);seams=[[t,a[3],float(np.min(np.linalg.norm(a[2][:,1],axis=1))),float(np.max(np.linalg.norm(a[2][:,1],axis=1)))] for t,a in data]
    # Any measured variation of the physical seam height is retained in the new cylinder's axial Gram.
    form=Path(output)/'true-cylindrical-sleeve-from-the-changed-initial-fifth-sphere.json'
    result=dict(parent_layers=28,rim_spectrum_sample=speed_error,old_seams=seams,axial_cylinder_relative_error=max(abs((a[3]/data[0][1][3])**2-1) for _,a in data),working=[],full=[])
    def save():
        tmp=form.with_suffix('.partial');tmp.write_text(json.dumps(result,separators=(',',':')));tmp.replace(form)
    if not prior:save()
    baseline=eval_local(data,work,None);print('TRUE FIFTH SLEEVE SEAMS',seams[0],hspread,speed_error,'OLD LOCAL',baseline,flush=True)
    opts=[(a,b,dh,c) for a,b in ((.002,.024),(.005,.045),(.012,.08),(.025,.135),(.045,.205),(.075,.285))
                       for dh in (.12,.36,.72) for c in (.45,.9,1.)]
    if prior:
        form=form.with_name('matched-axial-shift-and-true-cylinder-on-the-twenty-eighth-fifth-sphere.json')
        vref=float(np.median(data[0][1][2][:,1,2]))
        if vref<=0:raise ArithmeticError(('waist cap should leave upwards',vref))
        opts=[]
        for bb in (.009,.017,.024,.031):
            for rel in (.92,1.,1.06):
                for ratio in (1.,1.12):
                    vel=rel*vref;dh=ratio*vel*bb/data[0][1][3]
                    if dh>=.87:continue
                    for aa in (.22*bb,.55*bb):
                        for skew in (-8.,0.,8.):
                            opts.append((aa,bb,dh,1/ratio,skew,.13))
        result['old_pair']=[float(t_bad),q1.tolist(),q2.tolist(),float(p[2]),int(jj>=len(z))]
        result['matched_outgoing_speed']=vref
    for p in opts:
        local,w=eval_local(data,work,p);result['working'].append(dict(parameter=p,peak=local,where=w))
    def merit(row):
        e,f=row['peak'];return e+2*max(0.,f-1.)
    best=sorted(result['working'],key=merit)[:2]
    for row in [dict(parameter=None),*best]:
        P=row['parameter'];a,d=all_fees(data,work,P);row=dict(parameter=P,rows=a,where=d)
        result['full'].append(row);save();print('WHOLE FIFTH SLEEVE AND CHANGED TRUE INITIAL GRAM',P,np.max(np.asarray(a)[:,1:],axis=0),flush=True)
    test=grid(31,73,.883)
    if prior:
        yy,uu=np.meshgrid(np.linspace(.00031,.0387,51),np.arange(37)/37+.0013,indexing='ij')
        test=np.unique(np.vstack([test,np.array(hot),np.c_[yy.ravel(),uu.ravel()]]),axis=0)
    tests=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,.147,.589,.931])
    # Keep a single best nonzero world as an explicit candidate, including its independent failed constraints.
    picked=min(result['full'][1:],key=lambda p:(lambda a:a[0]+2*max(a[1]-1,0)+1.3*max(a[2]-1,0)+2*max(a[3],0))(np.max(np.asarray(p['rows'])[:,1:],axis=0)))
    fresh=[(float(t),prepare(t,test)) for t in tests];P=picked['parameter']
    result['selected_explicit_sleeve']=P;result['independent'],result['independent_where']=all_fees(fresh,test,P);save()
    print('FRESH FIFTH SLEEVE',P,np.max(np.asarray(result['independent'])[:,1:],axis=0),flush=True)


def transfer_true_inner_rings(registered,cylinder,r,output,paths,prior_path,rings_path=None):
    """Move full initial rings by a radially varying proper pose, then price the true transition."""
    from scipy.spatial.transform import Rotation
    b=[json.loads(p.read_text()) for p in paths];prior=json.loads(prior_path.read_text())
    if [len(v['accepted_world_layers']) for v in b]!=[4,5,6,2,5,6]:raise ValueError('wrong initial and physical chain')
    ts=np.asarray(b[-1]['times'])
    def restore(t,q):
        z=registered(float(t),q)
        for v in b:
            for f in v['accepted_world_layers']:z=interpolate_layer(z,t,v['times'],f)
        return z
    rim=np.array([.21,.45,.64,.79,.91,.96]);nang=64
    addr=np.c_[np.repeat(rim,nang),np.tile(np.arange(nang)/nang,len(rim))]
    if rings_path:
        saved=json.loads(rings_path.read_text())
        if not np.array_equal(ts,saved['times']) or not np.array_equal(rim,saved['material_knots']):raise ValueError('wrong true latitude pose')
        qctrl=np.asarray(saved['proper_quaternion_xyzw']);dctrl=np.asarray(saved['translations'])
    else:
        base=restore(0.,addr).reshape(len(rim),nang,6,3);qctrl=[];dctrl=[]
        for t in ts:
            xt=restore(t,addr).reshape(base.shape) if t else base;rot=[];off=[]
            for X,Y in zip(base,xt):
                x,y=X[:,0],Y[:,0];xp,yp=x.mean(0),y.mean(0)
                def frame(z):
                    T=z[:,1:3];return T/np.linalg.norm(T,axis=2)[:,:,None]
                dx=np.vstack((x-xp,.14*frame(X)[:,0],.18*frame(X)[:,1]));dy=np.vstack((y-yp,.14*frame(Y)[:,0],.18*frame(Y)[:,1]))
                U,_,V=np.linalg.svd(dy.T@dx);R=(U*np.array([1.,1.,np.linalg.det(U@V)]))@V
                q=Rotation.from_matrix(R).as_quat();q*=1 if q[3]>=0 else -1;d=yp-R@xp
                if t==0:q=np.array([0.,0.,0.,1.]);d=np.zeros(3)
                rot.append(q);off.append(d)
            qctrl.append(rot);dctrl.append(off)
        qctrl=np.array(qctrl);dctrl=np.array(dctrl)
    if qctrl[:,:,3].min()<.05:raise ArithmeticError('the common positive quaternion chart needs another center')
    def step(y,l,h):
        v=np.clip((y-l)/(h-l),0.,1.);S=v**3*(10-15*v+6*v*v)
        return S,30*v*v*(1-v)**2/(h-l),60*v*(1-v)*(1-2*v)/(h-l)**2
    def sweep(values,y):
        j=np.clip(np.searchsorted(rim,y,'right')-1,0,len(rim)-2)
        t,ty,tyy=step(y,rim[j],rim[j+1]);dv=values[j+1]-values[j]
        return values[j]+t[:,None]*dv,ty[:,None]*dv,tyy[:,None]*dv
    def skew(v):
        A=np.zeros((len(v),3,3))
        for i in range(3):
            j=(i+1)%3;k=(i+2)%3;A[:,k,j]=v[:,i];A[:,j,k]=-v[:,i]
        return A
    def pose(t,y,bend):
        j=min(max(0,np.searchsorted(ts,t,'right')-1),len(ts)-2);v=(t-ts[j])/(ts[j+1]-ts[j])
        Q=(1-v)*qctrl[j]+v*qctrl[j+1];B=(1-v)*dctrl[j]+v*dctrl[j+1]
        Q=Q[3]+bend*(Q-Q[3]);B=B[3]+bend*(B-B[3])
        h,h1,h2=sweep(Q,y);d,d1,d2=sweep(B,y)
        n=np.linalg.norm(h,axis=1)[:,None];q=h/n;dot=(q*h1).sum(1)[:,None];p=(h1-dot*q)/n
        pp=(h2-(h2*q).sum(1)[:,None]*q-2*dot*p)/n-(p*p).sum(1)[:,None]*q
        U,U1,U2=map(skew,(q[:,:3],p[:,:3],pp[:,:3]))
        w,w1,w2=q[:,3,None,None],p[:,3,None,None],pp[:,3,None,None]
        R=np.eye(3)+2*(w*U+U@U)
        R1=2*(w1*U+w*U1+U1@U+U@U1)
        R2=2*(w2*U+2*w1*U1+w*U2+U2@U+2*U1@U1+U@U2)
        return R,R1,R2,d,d1,d2
    def template(t,q,initial,bend):
        R,R1,R2,d,d1,d2=pose(t,q[:,0],bend)
        xx=np.einsum('nij,nkj->nki',R,initial)
        xx[:,0]+=d;xx[:,1]+=np.einsum('nij,nj->ni',R1,initial[:,0])+d1
        xx[:,3]+=np.einsum('nij,nj->ni',R2,initial[:,0])+2*np.einsum('nij,nj->ni',R1,initial[:,1])+d2
        xx[:,4]+=np.einsum('nij,nj->ni',R1,initial[:,2])
        return xx
    def compose(q,t,z,z0,model,bank):
        if model is None or t==0:return z
        lo,hi,bend,gain=model
        if (t,bend) not in bank:bank[t,bend]=template(t,q,z0,bend)
        C=bank[t,bend];D=C-z;w,wy,wyy=step(q[:,0],lo,hi);out=z+gain*w[:,None,None]*D
        out[:,1]+=gain*wy[:,None]*D[:,0]
        out[:,3]+=gain*(2*wy[:,None]*D[:,1]+wyy[:,None]*D[:,0])
        out[:,4]+=gain*wy[:,None]*D[:,2]
        return out
    def grid(n,m,p,hot):
        Y,U=np.meshgrid(np.unique(np.r_[.001,.005,.0203333,.0213333,.0271,.093,.221,.419,.61,.847,.876,.913,.973,.998,(np.arange(n)+p)/n]),
                     (np.arange(m)+p)/m,indexing='ij')
        return np.unique(np.vstack((np.c_[Y.ravel(),U.ravel()],np.asarray(hot).reshape(-1,2),[1.,0.])),axis=0)
    if rings_path:
        return register_actual_whole_latitudes(restore,compose,grid,cylinder,r,output,saved,prior)
    pair=prior['old_pair'];hot=[pair[1],pair[2]]
    for item in prior['independent_where']:
        hot.extend((item['ordinary'],item['focal'],item['cylinder']['material']))
    hot=[q if q[0]!=1 else [1.,0.] for q in hot]
    tw=np.unique(np.r_[ts,pair[0],.9930555555555556,prior['independent'][np.argmax(np.asarray(prior['independent'])[:,2])][0]])
    work=grid(27,65,.383,hot);Z=[restore(t,work) for t in tw]
    def scalar(z,z0):
        T=z[:,1:3];T0=z0[:,1:3];h=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));h0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
        J=h0@T;g=np.linalg.eigvalsh(J@J.swapaxes(1,2))
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        B=np.einsum('ni,nji->nj',N,z[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        return [float(np.max(abs(g-1))),float(r*np.max(abs(np.linalg.eigvalsh(h@B@h.swapaxes(1,2)))))]
    def full(q,times,values,param):
        rows=[];addr=[];grads=[]
        for t,z in zip(times,values):
            trial=compose(q,t,z,values[0],param,{})
            s,I=fast_contact(trial,values[0],r,cylinder(t,q));i=int(np.argmax(I['dscore']));j=int(I['endpoint'][i])
            rows.append([float(t),*s.tolist()]);addr.append([q[np.argmax(I['gram_error'])].tolist(),q[np.argmax(I['focal'])].tolist(),q[i].tolist(),q[j%len(q)].tolist(),j>=len(q)])
        return dict(model=param,rows=rows,hotspots=addr,peak=np.max(np.asarray(rows)[:,1:],axis=0).tolist())
    base_full=full(work,tw,Z,None);old=base_full['peak'];records=[];bank={}
    def merit(v):
        return v[0]+1.5*max(v[1]-1.,0.)+1.2*max(v[2]-1.,0.)+2*max(v[3],0.)
    def score(m):
        peak=np.max([scalar(compose(work,t,z,Z[0],m,bank),Z[0]) for t,z in zip(tw,Z)],axis=0)
        return dict(model=m,local=peak.tolist(),cost=peak[0]+1.5*max(peak[1]-1.,0.))
    for lo,hi in ((.04,.33),(.09,.51),(.15,.69),(.21,.81),(.28,.91),(.39,.96)):
        for bend in (0.,.35,.75,1.):
            for gain in (.0625,.1875,.375,.625,1.):
                records.append(score((lo,hi,bend,gain)))
    records.sort(key=lambda x:x['cost'])
    take=records[:5]+[min((v for v in records if v['model'][3]==g),key=lambda z:z['cost']) for g in (.375,.625,1.)]
    selected=[];done=set()
    for row in take:
        model=row['model']
        if model in done:continue
        done.add(model);item=full(work,tw,Z,model);selected.append(item)
        print('ACTUAL WHOLE RINGS AND TWO PHYSICAL SIGNS',model,item['peak'],flush=True)
    picked=min(selected,key=lambda v:merit(v['peak']))
    out=Path(output);dest=out/'moving-whole-inner-latitudes-of-the-actual-changing-initial-and-final-fifth-sphere.json'
    data=dict(material_knots=rim.tolist(),times=ts.tolist(),proper_quaternion_xyzw=qctrl.tolist(),translations=dctrl.tolist(),
              old=base_full,local=records,complete=selected,selected=picked['model'])
    dest.write_text(json.dumps(data,separators=(',',':')));del bank
    for row in selected:
        for a in row['hotspots']:hot.extend(a[:4])
    fresh=grid(33,79,.819,hot);tt=np.unique(np.r_[tw,(tw[:-1]+tw[1:])/2,.041,.349,.713,.937]);V=[restore(t,fresh) for t in tt]
    data['fresh_original']=full(fresh,tt,V,None);data['fresh_selected']=full(fresh,tt,V,picked['model'])
    dest.write_text(json.dumps(data,separators=(',',':')))
    print('INDEPENDENT WHOLE FIFTH LATITUDE TEMPLATE',picked['model'],data['fresh_original']['peak'],data['fresh_selected']['peak'],flush=True)

def register_actual_whole_latitudes(restore,compose,grid,cylinder,r,output,saved,prior):
    """Fit an increasing circle map and an actual isotropic change of each spatial latitude."""
    from itertools import product
    ts=np.asarray(saved['times']);ny=34;nu=92
    ys=np.arange(ny+1)/ny;ys[0]=.00017;ys[-1]=.99983
    uu=np.arange(nu)/nu;yy,aa=np.meshgrid(ys,uu,indexing='ij');qfit=np.c_[yy.ravel(),aa.ravel()]
    old=saved['fresh_original']['peak'];rejected=saved['fresh_selected']['peak']
    if old[0]>rejected[0] or old[1]>rejected[1]:raise ArithmeticError('verify selected physical parent')
    import os
    previous=list((Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('physical-circumference-and-positive-registered-angle-on-the-whole-fifth-sphere.json'))
    if len(previous)>1:raise ValueError('ambiguous registered circumference body')
    if previous:
        prev=json.loads(previous[0].read_text());arr=np.load(previous[0].parent/'actual-full-latitude-length-and-increasing-angle-controls.npz')
        if not np.array_equal(ts,arr['times']):raise ValueError('wrong complete angular clock')
        controls=arr['control'];lower=prev['minimum_fitted_circle_slope'];output=Path(output)
    else:
        controls=[];lower=1.
        for t in ts:
            z=restore(t,qfit).reshape(ny+1,nu,6,3)
            speed=np.linalg.norm(z[:,:,2],axis=2)
            lengths=np.c_[np.zeros(ny+1),np.cumsum((speed+np.roll(speed,-1,axis=1))/(2*nu),axis=1)]
            lens=lengths[:,-1];cdf=lengths/lens[:,None]
            if np.min(np.diff(cdf,axis=1))<=0:raise ArithmeticError('nonregular material circle in prior field')
            if t==0:reference=cdf.copy();rlen=lens.copy()
            mapped=np.stack([np.interp(v[:-1],w,np.arange(nu+1)/nu) for v,w in zip(reference,cdf)])
            disp=mapped-uu;loglen=np.log(rlen/lens)
            if t==0:disp*=0;loglen*=0
            lower=min(lower,float(np.min(nu*np.diff(np.c_[mapped,mapped[:,0]+1.],axis=1))))
            controls.append(np.c_[loglen,z[:,:,0].mean(axis=1),disp])
        controls=np.asarray(controls);output=Path(output)
        np.savez_compressed(output/'actual-full-latitude-length-and-increasing-angle-controls.npz',times=ts,control=controls)
    def cutoff(y):
        def smooth(z):
            x=np.clip(z,0.,1.);return np.array([x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)])
        a=smooth((y-.013)/.12);b=smooth((.997-y)/.105)
        a[1]/=.12;a[2]/=.12**2;b[1]/=-.105;b[2]/=.105**2
        return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]])
    def cubic(x,n,periodic):
        z=x*n;j=np.floor(z).astype(int);v=z-j;h=1.-v
        ids=j[:,None]+np.arange(-1,3)
        ids=ids%n if periodic else np.clip(ids,0,n)
        w0=np.array([h**3,4-6*v*v+3*v**3,1+3*v+3*v*v-3*v**3,v**3]).T/6
        w1=n*np.array([-3*h*h,9*v*v-12*v,3+6*v-9*v*v,3*v*v]).T/6
        w2=n*n*np.array([6*h,18*v-12,6-18*v,6*v]).T/6
        return ids,(w0,w1,w2)
    def coefficients(t,q):
        k=int(np.clip(np.searchsorted(ts,t,'right')-1,0,len(ts)-2));u=(t-ts[k])/(ts[k+1]-ts[k])
        ctrl=(1-u)*controls[k]+u*controls[k+1]
        iy,wy=cubic(q[:,0],ny,False);ia,wa=cubic(q[:,1],nu,True)
        rd=np.array([np.einsum('nk,nkd->nd',v,ctrl[iy,:4]) for v in wy])
        window=cutoff(q[:,0]);log=rd[:,:,0];c=rd[:,:,1:4]
        g0,g1,g2=window
        log=np.array([g0*log[0],g1*log[0]+g0*log[1],g2*log[0]+2*g1*log[1]+g0*log[2]])
        A=ctrl[iy[:,:,None],4+ia[:,None,:]]
        def part(i,j):return np.einsum('nk,nkl,nl->n',wy[i],A,wa[j])
        v,vy,va,vyy,vya,vaa=[part(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        phase=np.array([g0*v,g1*v+g0*vy,g0*va,g2*v+2*g1*vy+g0*vyy,g1*va+g0*vya,g0*vaa]).T
        return phase,log,c
    def moved(t,q,v,phase,log,c,amplitude,scale):
        d=map_identity(q);d[:,:,1]+=amplitude*phase;d[:,0,1]%=1.
        if np.min(d[:,2,1])<min(1.,lower)-1e-11:raise ArithmeticError('increasing-circle interpolation lost its lower bound')
        z=pullback(v,d)
        lv,ly,lyy=scale*log;s=np.exp(lv);sy=s*ly;syy=s*(lyy+ly*ly);s=s[:,None];sy=sy[:,None];syy=syy[:,None]
        delta=z[:,0]-c[0];dy=z[:,1]-c[1]
        w=z*s[:,None,:]
        w[:,0]+=(1-s)*c[0];w[:,1]+=(1-s)*c[1]+sy*delta
        w[:,3]+=(1-s)*c[2]+2*sy*dy+syy*delta;w[:,4]+=sy*z[:,2]
        return w
    def data(t,q):
        phase,log,c=coefficients(float(t),q);return phase,log,c
    def exact(t,q,alpha,scale):
        phase,log,c=data(t,q);shift=q.copy();shift[:,1]=(shift[:,1]+alpha*phase[:,0])%1.
        return moved(t,q,restore(t,shift),phase,log,c,alpha,scale)
    if previous:
        from r940_integrate_the_six_rigid_velocities_and_the_arclength_phase_on_every_spatial_latitude_of_the_actual_fifth_sphere import run
        def merit(item):
            g,f,b,c=item['peak'];return g+1.5*max(0.,f-1.)+1.2*max(0.,b-1.)+2*max(0.,c)
        parent=min(prev['fresh'],key=merit)['parameters']
        def actual(t,q):
            if max(parent)==0:return restore(t,q)
            return exact(t,q,*parent)
        return run(actual,grid,cylinder,r,output,prev,parent,ts,cubic,cutoff,pullback,map_identity,fast_contact)
    p=np.array([[.2912,.2387],[.7973,.6803],[.8881,.1981]])
    test_t=.737;direction=np.array([.413,-.287]);base=exact(test_t,p,.75,.55);e=3e-5
    zp=exact(test_t,p+e*direction,.75,.55);zm=exact(test_t,p-e*direction,.75,.55)
    fd=(zp[:,1:3]-zm[:,1:3])/(2*e)
    j=np.stack((direction[0]*base[:,3]+direction[1]*base[:,4],direction[0]*base[:,4]+direction[1]*base[:,5]),axis=1)
    err=float(np.max(abs(j-fd)/(1+abs(j))))
    if err>3e-4:raise ArithmeticError(('actual angle and latitude-scale composed second derivatives',err))
    hot=[]
    for label in ('fresh_original','fresh_selected'):
        for w in saved[label]['hotspots']:hot.extend(w[:4])
    hot.extend(prior['old_pair'][1:3]);hot=[q if q[0]<1 else [1.,0.] for q in hot]
    tw=np.unique(np.r_[ts,prior['old_pair'][0],.9930555555555556]);work=grid(18,37,.481,hot)
    options=list(product((0.,.25,.65,1.),(0.,.25,.65,1.)))
    out=dict(derivative_error=err,minimum_fitted_circle_slope=lower,source_layers=28,previous_rejection=rejected,work=[],fresh=[])
    dest=output/'physical-circumference-and-positive-registered-angle-on-the-whole-fifth-sphere.json'
    def save():
        tmp=dest.with_suffix('.partial');tmp.write_text(json.dumps(out,separators=(',',':')));tmp.replace(dest)
    def price(q,times,params,phase):
        result={p:dict(parameters=p,rows=[],contacts=[]) for p in params};z0=restore(0.,q)
        for t in times:
            u,log,c=data(t,q);cy=cylinder(t,q);raw=restore(t,q);geometry={}
            for alpha in sorted(set(p[0] for p in params)):
                shift=q.copy();shift[:,1]=(shift[:,1]+alpha*u[:,0])%1.
                vals=raw if not alpha or t==0 else restore(t,shift)
                for a,scale in (p for p in params if p[0]==alpha):
                    z=moved(t,q,vals,u,log,c,a,scale)
                    # Relabeling affects the measurement sites, so also test unchanged material sites in the image.
                    if alpha:
                        if scale not in geometry:
                            unregistered=moved(t,q,raw,u*0,log,c,0.,scale)
                            geometry[scale]=fast_contact(unregistered,z0,r,cy)
                        rawval,info=geometry[scale]
                    m,I=fast_contact(z,z0,r,cy)
                    loc=[q[np.argmax(I['gram_error'])].tolist()]
                    for key,j in (('focal',1),('dscore',2)):
                        picked=info if alpha and rawval[j]>=m[j] else I
                        i=int(np.argmax(picked[key]));loc.append(q[i].tolist())
                        if key=='dscore':loc.append(q[picked['endpoint'][i]%len(q)].tolist())
                    if alpha:m[1:]=np.maximum(m[1:],rawval[1:])
                    v=result[(a,scale)];v['rows'].append([float(t),*m.tolist()]);v['contacts'].append(loc)
        for v in result.values():v['peak']=np.asarray(v['rows'])[:,1:].max(0).tolist()
        out[phase]=list(result.values());save()
        return result
    save();print('TRUE LATITUDE TANGENT AND RADIAL COMPOSITION CHECK',err,lower,flush=True)
    working=price(work,tw,options,'work')
    def merit(v):
        g,f,b,c=v['peak'];return g+1.5*max(0.,f-1.)+1.2*max(0.,b-1.)+2*max(0.,c)
    candidates=sorted((p for p in options if p!=(0.,0.)),key=lambda p:merit(working[p]))
    for p in candidates[:4]:print('ACTUAL FIFTH CHANGED CIRCUIT',p,working[p]['peak'],flush=True)
    for row in working.values():
        for feet in row['contacts']:hot.extend(feet)
    test=grid(27,59,.812,hot);tt=np.unique(np.r_[tw,(tw[:-1]+tw[1:])/2,.053,.271,.439,.754,.939])
    res=price(test,tt,[(0.,0.),*candidates[:2]],'fresh')
    pick=min(candidates[:2],key=lambda p:merit(res[p]));out['chosen']=list(pick);save()
    print('FRESH ENTIRE INITIAL AND CHANGED FIFTH CIRCUMFERENCES',pick,res[(0.,0.)]['peak'],res[pick]['peak'],flush=True)
