"""Extend the retained physical load matrix by two new whole fields and by new temporal and spatial contacts."""
from canonical_joint_normal import (np,Path,json,CanonicalWorld,material,Station,E,SH,B,Retract,variation,
                                   GeometryConstraints,moment,invariants,at_coeff,report)
from transported_rays import MaterialContactRays


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    source=json.loads(Path('canonical_world_selection.json').read_text())['source']
    world=CanonicalWorld(p,source);cap=world.lam*world.cap
    bank=np.load(p/'canonical-normal-density-physical-shape-directions.npz')
    full=np.load(p/'complete-simultaneous-density-normal-world-steps.npz')
    old=np.load(p/'actual-canonical-physical-contact-harmonic-and-signed-differentials.npz')
    if any(str(v['source'])!=source for v in (bank,full,old)):raise ValueError('physical source mismatch')
    ts=bank['time']
    if not np.array_equal(ts,full['time']) or not np.array_equal(ts,old['time']):raise ValueError('time mismatch')
    new=np.moveaxis(full['coeff'],0,1)/.035
    shape=np.concatenate([bank['cartesian'],new],axis=1);nw=shape.shape[1]
    target=material((65,73),.549);extra=[];aff=[];ens=[];mom=[];checks=[]
    for i,t in enumerate(ts):
        st=Station(world,t);R=E.Basis(st.Z,*SH,2);X=world.jets(t,target);P=E.Basis(target,*SH,2)
        g=GeometryConstraints(X,cap/10,cap if i==0 else None,100)
        sel=slice(*old['row_offsets'][i:i+2])
        if len(g.values)!=len(old['contact_values'][sel]) or abs(g.values-old['contact_values'][sel]).max()>3e-11:
            raise ArithmeticError('archived contact ordering changed')
        et=[];cols=[];ej=[];mj=[];end=i in (0,len(ts)-1)
        if end:Xe=world.jets(t,world.labels);Pe=E.Basis(world.labels,*SH,2)
        for c in new[i]:
            mv=R.jets(c);eta=-st.op.R@variation(st.harmonic,mv,st.shape);et.append(eta)
            def returned(F,V):
                _,a=Retract(F,B,1.).apply(np.zeros(6),eta[:,None]);return V+a[0]
            V=returned(X,P.jets(c));cols.append(g.column(V))
            if i in (0,len(ts)-1):checks.append(g.check(V))
            if end:
                ej.append(returned(Xe,Pe.jets(c))[:,0]);d=returned(st.W,mv)
                eps=7e-7
                lo=moment(invariants(st.W-eps*d,st.shape)[1]);hi=moment(invariants(st.W+eps*d,st.shape)[1]);mj.append((hi-lo)/(2*eps))
        aff.append(et);extra.append(np.column_stack(cols))
        if end:ens.append(ej);mom.append(mj)
    params=dict(old);params.update(affine_response=np.concatenate([old['affine_response'],aff],axis=1),
               contact_jacobian=np.column_stack([old['contact_jacobian'],np.vstack(extra)]),
               moment_jacobian=np.concatenate([old['moment_jacobian'],mom],axis=1),
               motion_jacobian=np.concatenate([old['motion_jacobian'],ens],axis=1))
    if max(checks)>3e-5:raise ArithmeticError(('new shape columns in the original contact inequalities',checks))
    np.savez_compressed(out/'augmented-physical-contact-harmonic-and-signed-differentials.npz',**params)
    # These are the actual worst time labels selected by the prior nonlinear trials.
    probes=material((75,87),.483);groups=[]
    for member,mode,fraction in ((2,0,1/32),(3,0,1/8),(7,1,1/32),(8,1,1/8)):
        row=np.load(p/f'whole-normal-newton-physical-trial-{member}.npz')
        g=row['geometry'];t=row['time'];ids=np.unique(np.r_[np.argsort(-g[:,0])[:4],np.argsort(-g[:,1])[:4]])
        groups.extend([(float(t[i]),mode,fraction,float(max(g[i,:2]))) for i in ids])
    data=[];deriv=[];columns=[];offset=[0];labels=[];source_index=[];fd=[]
    for k,(t,mode,fraction,original_max) in enumerate(groups):
        st=Station(world,t);ref=world.jets(t,probes);spline=at_coeff(t,ts,new[:,mode])
        # The stored full-field controls have been normalized by 0.035.
        a=.035*fraction;corr,_,_=st.correction(spline,a)
        V=E.Basis(probes,*SH,2).jets(spline);actual=st.evaluate(ref,V,a,corr)
        faulty=GeometryConstraints(actual,cap/10,cap if t==0 else None,15)
        peak=max(faulty.max_curvature,faulty.full_sampled_chord_upper)
        if abs(peak-original_max)>2e-8:raise ArithmeticError(('archived actual failed constraint',t,mode,peak,original_max))
        rays=MaterialContactRays(faulty,ref,cap)
        idx=min(len(ts)-2,max(0,np.searchsorted(ts,t,side='right')-1));x=(t-ts[idx])/(ts[idx+1]-ts[idx]);x=x*x*(3-2*x)
        source_index.append((idx,idx+1))
        small=ref[rays.sites];db=E.Basis(probes[rays.sites],*SH,2);rb=E.Basis(st.Z,*SH,2)
        ret=Retract(small,B,1.);cols=[]
        for knot,weight in ((idx,1-x),(idx+1,x)):
            for c in shape[knot]:
                if weight==0:cols.append(np.zeros(len(rays.val)));continue
                rv=rb.jets(c);e=-st.op.R@variation(st.harmonic,rv,st.shape)
                _,cc=ret.apply(np.zeros(6),e[:,None]);dv=db.jets(c)+cc[0]
                col=rays.action(dv)
                if not cols and k in (0,len(groups)-1):
                    step=2e-7;full_v=np.zeros_like(ref);full_v[rays.sites]=dv
                    num=(faulty.price_selected(ref+step*full_v)-faulty.price_selected(ref-step*full_v))/(2*step)
                    fd.append(abs(num-col).max()/max(1.,abs(col).max()))
                cols.append(weight*col)
        keep=rays.proposed>.945
        if not np.any(keep):continue
        data.extend(rays.val[keep]);deriv.extend(np.array(cols).T[keep])
        columns.append(np.arange(idx*nw,(idx+2)*nw));offset.append(len(data))
        labels.append([t,mode,fraction,original_max,int(keep.sum())])
    if fd and max(fd)>3e-5:raise ArithmeticError(('transported contact derivatives',fd))
    np.savez_compressed(out/'additional-nonlinear-gate-exchange-for-both-true-normal-directions.npz',offset=offset,
               columns=columns,values=data,rows=deriv,labels=labels,fd=fd,source=source)
    info=dict(original_saved_inequalities=len(old['contact_values']),original_columns=old['contact_jacobian'].shape[1],
              expanded_columns=nw,full_direction_fd=max(checks),actual_failed_material_groups=len(labels),
              additional_signed_constraints=len(data),transported_true_fd=fd,phases=labels)
    report(out,'augmented-true-normal-cone-and-transferred-failure-checks.json',info)
    print('both complete normal fields and their actual independent rejected contact sites',info,flush=True)


if __name__=='__main__':main()
