"""Change five complete bent spheres against the same full material tensor and read both signed tubes."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import solve

import r939_register_both_true_continued_polar_sections_at_one_physical_horizontal_bearing_before_mixing_their_heights_and_radii as bearing
import r939_enclose_the_complete_lower_mouth_position_longitude_and_level_speed_over_a_positive_section_continuation as box

narrow=bearing.narrow
moving=narrow.moving
parent=moving.parent
G=moving.G
PER=2*np.pi


def taper(x,a,b):
    w=np.clip((x-a)/(b-a),0.,1.)
    return w**3*(10+w*(-15+6*w))


def forms(f,c,x,u,want):
    ws=[];js=[];ts=[];ds=[]
    for i in range(0,len(x),f.fit['operator_chunk']):
        sl=slice(i,i+f.fit['operator_chunk']);a=f.material(x[sl],u[sl]+f.tau*PER/4,c,want)
        sc=f.ref.scale(x[sl])
        ts.append(a[0][1:3].transpose(1,0,2)/sc[:,:,None]);ws.append(a[0]);js.append(a[1])
        if want:ds.append(a[2].transpose(1,0,2,3)/sc[:,:,None,None])
    W=np.concatenate(ws,axis=1);T=np.concatenate(ts);X=W[0,:,:2];U=W[1:3,:,:2]
    ph=(X[:,0]*U[:,:,1]-X[:,1]*U[:,:,0])/np.sum(X**2,axis=1)
    z=W[1,:,2]*ph[1]-W[2,:,2]*ph[0]
    return dict(I=T@T.transpose(0,2,1),T=T,dT=np.concatenate(ds) if want else None,W=W,J=np.concatenate(js),gj=z)


def shared(allfields,x,fit):
    w=fit['tensor_weights'];a,b=fit['tensor_collar'];gate=taper(x,a,b)*taper(1-x,a,b)
    mean=np.einsum('i,inab->nab',w,np.stack([p['I'] for p in allfields]))
    return gate[:,None,None]*mean+(1-gate)[:,None,None]*np.eye(2),gate


def stress(fields,x,active,want,fit):
    M,gate=shared(fields,x,fit);li=np.linalg.inv(np.linalg.cholesky(M))
    rr=[];gg=[]
    for j,field in enumerate(fields):
        eig,V=np.linalg.eigh(li@field['I']@li.transpose(0,2,1))
        if eig.min()<1e-10:raise ArithmeticError('Nearly singular physical Gram')
        rr.append(np.log(eig))
        if want:
            v=li.transpose(0,2,1)@V
            T=fields[active]['T'];D=fields[active]['dT']
            y=np.einsum('nri,nrd->nid',v,T)
            dy=np.einsum('nri,nrdk->nidk',v,D)
            dI=2*np.einsum('nid,nidk->nik',y,dy)
            multiplier=(-fit['tensor_weights'][active]*gate)[:,None]
            if j==active:multiplier=multiplier+1/eig
            gg.append(dI*multiplier[:,:,None])
    r=np.asarray(rr).ravel();n=len(r)
    J=np.concatenate(gg).reshape(n,-1) if want else None
    count=min(n,fit['tensor_worst_count'])
    hot=np.argsort(abs(r))[-count:];peak=r[hot[-1]];w=fit['tensor_tail_weight']
    res=np.r_[r/np.sqrt(n),w*r[hot]/np.sqrt(count),fit['tensor_max_weight']*peak]
    A=np.vstack((J/np.sqrt(n),w*J[hot]/np.sqrt(count),fit['tensor_max_weight']*J[hot[-1]])) if want else None
    return res,A,dict(maxlog=float(abs(peak)),gram=float(abs(np.expm1(r)).max()),rms=float(np.sqrt(np.mean(r*r))))


def physical(f,c,x,u,hard,linear):
    res,J,stats=moving.shape_rows(f,x,u,c,hard,linear);w=f.fit['bend_weight']
    return w*res,w*J if linear else None,stats


def block(family,controls,hard,idx,train,guard,bend,archive,stage):
    f=family[idx];c=controls[idx];fit=f.fit;ridge=fit['start_ridge'];hist=[];fd=None
    xt,ut=train;xg,ug=guard
    tr=[forms(F,a,xt,ut,False) for F,a in zip(family,controls)]
    gd=[forms(F,a,xg,ug,False) for F,a in zip(family,controls)]
    def evaluate(ct,want):
        tr[idx]=forms(f,ct,xt,ut,want);gd[idx]=forms(f,ct,xg,ug,False)
        r,A,m=stress(tr,xt,idx,want,fit);v,_,h=stress(gd,xg,idx,False,fit)
        k,J,p=physical(f,ct,*bend,hard,want)
        score=float(r@r+k@k+.55*(v@v))
        return np.r_[r,k],np.vstack((A,J)) if want else None,dict(score=score,train=m,guard=h,k=p['k'],
              balls=p['ball'],height_jac=float(min(tr[idx]['gj'].min(),gd[idx]['gj'].min())),
              material_jac=float(min(tr[idx]['J'].min(),gd[idx]['J'].min())))
    for it in range(fit['block_iterations']):
        v,A,old=evaluate(c,True);H=A.T@A;diag=np.maximum(np.diag(H),1e-5)
        if fd is None:
            rng=np.random.default_rng(841+idx);d=rng.standard_normal(f.size);d/=np.linalg.norm(d);eps=1.e-7
            # Read a fixed eigenbranch at every test point, independent of sorting the tail rows.
            x=xt[::23];u=ut[::23];ff=[forms(F,a,x,u,F is f) for F,a in zip(family,controls)]
            _,DD,_=stress(ff,x,idx,True,fit);nr=2*len(x)*len(family)
            source=ff[idx];baseM,_=shared(ff,x,fit);li=np.linalg.inv(np.linalg.cholesky(baseM))
            fixed=[];separation=[]
            for hfield in ff:
                ev,V=np.linalg.eigh(li@hfield['I']@li.transpose(0,2,1))
                fixed.append(li.transpose(0,2,1)@V)
                separation.append(np.repeat((ev[:,1]-ev[:,0])[:,None],2,axis=1))
            predicted=DD[:nr]@d
            def test(s):
                fp=list(ff);fp[idx]=forms(f,c+s*d,x,u,False)
                m,_=shared(fp,x,fit);v=[]
                for field,rays in zip(fp,fixed):
                    top=np.einsum('nri,nrs,nsi->ni',rays,field['I'],rays)
                    bot=np.einsum('nri,nrs,nsi->ni',rays,m,rays)
                    v.append(np.log(top/bot))
                return np.concatenate(v).ravel()/np.sqrt(nr),stress(fp,x,idx,False,fit)[0][:nr],fp[idx]['I']
            plus=test(eps);minus=test(-eps)
            qref=(plus[0]-minus[0])/(2*eps);eref=(plus[1]-minus[1])/(2*eps)
            iref=(plus[2]-minus[2])/(2*eps)
            tangent=np.einsum('nrdk,k->nrd',source['dT'],d)
            ipred=tangent@source['T'].transpose(0,2,1)+source['T']@tangent.transpose(0,2,1)
            def err(p,v):return float(abs(p-v).max()/max(1.,abs(v).max()))
            gap=np.asarray(separation).ravel()
            simple=gap>1.e-3
            site=np.argmax(abs(predicted-eref));ind=np.unravel_index(site,(len(family),len(x),2))
            fd=dict(fixed_ray=err(predicted,qref),true_gram=err(ipred,iref),
                    separated_eigen=err(predicted[simple],eref[simple]) if simple.any() else None,
                    all_sorted_eigen=err(predicted,eref),worst_gap=float(gap[site]),worst=[int(v) for v in ind],
                    coordinate=[float(x[ind[1]]),float(u[ind[1]])])
            print('FIVE_GENERAL_METRIC differential',json.dumps(dict(stage=stage,phase=idx,**fd)),flush=True)
            if fd['true_gram']>.002 or fd['fixed_ray']>.002 or (fd['separated_eigen'] or 0.)>.003:
                raise ArithmeticError('Actual covariance or its simple generalized eigenbranch disagrees '+str(fd))
        raw=solve(H+np.diag(ridge*diag),-A.T@v,assume_a='pos');step,parts=moving.admissible_step(f,c,raw)
        trial_log=[];success=False
        for h in fit['amplitudes']:
            cand=c+h*step
            try:_,_,vnew=evaluate(cand,False)
            except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as err:
                trial_log.append(dict(h=h,error=str(err)));continue
            ok=(vnew['score']<old['score']-1e-9 and vnew['height_jac']>fit['minimum_height_jac'] and
                vnew['guard']['maxlog']<=old['guard']['maxlog']*1.005+.001 and
                vnew['k']<=max(1/fit['tube_radius'],old['k'])*1.012+.005 and
                max(vnew['balls'])<=max(old['balls'])+.0025)
            trial_log.append(dict(h=h,accepted=bool(ok),read=vnew))
            if ok:c=cand;controls[idx]=c;success=True;break
        ridge=max(1e-6,.7*ridge) if success else min(1e8,7*ridge)
        hist.append(dict(before=old,trials=trial_log,accepted=success,blocks=parts,ridge=ridge))
        archive(hist,c,fd)
        if it>=3 and not any(z['accepted'] for z in hist[-4:]):break
    return c,hist,fd


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['operator'];fit=cfg['joint_step'];clock=parent.inlet.Clock(opt)
    b,h_old,q,H=opt['cap'];S=b/h_old;alpha=h_old*q;start=time.perf_counter_ns()
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);return parent.inlet.file_info(p)
    def emit(kind,v):
        print('FIVE_GENERAL_METRIC',kind,json.dumps(parent.inlet.plain(v),allow_nan=False),flush=True)
    def save():
        book['inner_ns']=time.perf_counter_ns()-start
        p=out/'current.tmp';p.write_text(json.dumps(parent.inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    seeds=[]
    for spec in cfg['control_inputs']:
        with np.load(src/spec['name']) as q:seeds.append(q['controls'].copy())
    data=[];marks=[]
    for rec in cfg['hard_inputs']:
        with np.load(src/rec['name']) as z:
            beta=float(z['beta']);tau=beta/.33
            f=narrow.analytic.Shoulder(z['u'],z['s'],z['source'],z['means'])
            rim=f.traces(opt['end']);u=z['edge_u'];lower=z['lower']
            s=fit['starting_h']+tau*(fit['terminal_h']-fit['starting_h'])
            data.append((tau,beta,s,rim,z['hardX'],z['hardN'],rec))
            marks.append((beta,lower,u))
    base={**opt,'cap':[S*fit['starting_h'],fit['starting_h'],alpha/fit['starting_h'],H],
          'beta':[0.,.0825,.165,.2475,.33]}
    paid=json.loads((src/'registered-initial-worlds.json').read_text())
    L=float(paid['length']);trace=paid['turns'];base['bridge_length']=L
    ref=narrow.JointClock(clock,base,fit)
    book=dict(length=L,turns=trace,phases=[],stages=[],reads=[])
    def grid(kind,index=0):
        return moving.grid(*fit[kind],index,fit['extra_stations'])
    train=grid('work_grid');guard=grid('guard_grid',1);bend=grid('shape_grid',1)
    F=[];C=[];hard=[];clouds=[]
    for i,(tau,beta,h,rim,X,N,rec) in enumerate(data):
        opt1={**base,'cap':[S*h,h,alpha/h,H]};stagefit=dict(fit)
        oldrow=paid['phases'][i];bounds=oldrow['continuations'];d=float(oldrow['lower_distance'])
        stagefit['physical_lower_distance']=d
        leg=bearing.RegisteredSections(rim,L,S,h,H,alpha,stagefit)
        surf=bearing.LayeredSurface(leg,clock,opt1,tau,stagefit);surf.ref=ref
        hd=moving.hard_sample(surf,(X,N),opt1,PER*np.arange(163)/163,alpha)
        si=np.arange(0,len(hd[0]),max(1,len(hd[0])//fit['work_hard_points']))
        wh=(hd[0][si],hd[1][si])
        t=2*tau;j=min(int(t),1);z=t-j;old=(1-z)*seeds[j]+z*seeds[j+1]
        candidates=[w for w in oldrow['seeds'] if w['min_height_jac']>fit['minimum_height_jac']]
        selected=min(candidates,key=lambda w:w['score'])
        c=old.copy();n=surf.sections[2].stop;c[:n]*=selected['shape'];c[n:]*=selected['material']
        c=surf.freeze_shape_layer(c);F.append(surf);C.append(c);hard.append(wh);clouds.append((X,N))
        book['phases'].append(oldrow);save()
    def read(label,full):
        layouts=fit['held_layouts'] if full else [fit['guard_grid']]
        for j,gr in enumerate(layouts):
            x,u=moving.grid(*gr,j,fit['held_extra'] if full else fit['extra_stations'])
            fs=[forms(f,c,x,u,False) for f,c in zip(F,C)]
            M,gate=shared(fs,x,fit);li=np.linalg.inv(np.linalg.cholesky(M))
            ref_file=None
            if full:
                sc=ref.scale(x);ref_file=file(f'common-full-tensor-{label}-{j}.npz',x=x,u=u,
                       reference=sc[:,:,None]*M*sc[:,None,:],normalizing_scale=sc,collar_weight=gate)
            for i,(f,field) in enumerate(zip(F,fs)):
                eg=np.linalg.eigvalsh(li@field['I']@li.transpose(0,2,1))
                row=dict(stage=label,layout=j,time=f.tau,gram=float(abs(eg-1).max()),
                    eigen=[float(eg.min()),float(eg.max())],height_jac=float(field['gj'].min()),
                    material_jac=float(field['J'].min()),reference=ref_file)
                if full:
                    gg,(oldgeom,k,n)=parent.entire(field['W'],x,u,clock,f.options,clouds[i])
                    row.update(k=gg['k'],curvature_site=gg['curvature_site'],balls=gg['ordered_ball_depth'],
                             D=gg['diameter_on_antipodal_sample'],max_abs_y=gg['max_abs_y'])
                    row['six']=file(f'five-moving-physical-sections-{i}-{j}.npz',x=x,u=u,
                                 six=field['W'],joint_eigen=eg,N=n,curvature=k,height_jac=field['gj'],label_jac=field['J'])
                book['reads'].append(row);emit('held' if full else 'starting_metric',row)
            save()
    book['reads']=paid['reads'];save()
    for stage in range(fit['rebase_rounds']):
        record=dict(stage=stage,blocks=[]);book['stages'].append(record)
        # The two ends and centre go first; all other times already enter every tensor and every strain derivative.
        for i in fit['update_order']:
            row=dict(time=F[i].tau,history=[]);record['blocks'].append(row)
            def archive(history,c,fd):
                row['history']=history;row['fd']=fd
                file(f'five-time-controls-{i}.npz',controls=c,layers=np.stack(F[i].layers))
                save()
            c,hist,fd=block(F,C,hard[i],i,train,guard,bend,archive,stage)
            C[i]=c
            emit('shape',dict(stage=stage,time=F[i].tau,steps=len(hist),accepted=sum(h['accepted'] for h in hist),
                 fd=fd,before=hist[0]['before'],last=hist[-1]['trials'][-1]))
        for i,f in enumerate(F):C[i]=f.freeze_shape_layer(C[i])
        read('rebase'+str(stage),False)
    for i,f in enumerate(F):
        row=book['phases'][i]
        row['definition']=file(f'five-complete-common-bearing-sphere-{i}.npz',
                 parameters=C[i],layers=np.stack(f.layers),lower_distance=f.leg.lower,
                 upper_distance=f.leg.upper,cap=f.options['cap'],phase=f.tau*PER/4,freq=f.cf,
                 knots=f.knots,length=L,reference_weights=fit['tensor_weights'],source_archive=data[i][-1]['sha256'])
    read('frozen',True)
    save();emit('complete',dict(inner_ns=book['inner_ns'],phase_definitions=[p['definition'] for p in book['phases']]))


if __name__=='__main__':main()
