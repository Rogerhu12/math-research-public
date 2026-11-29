"""Full-position curvature and both signed normal-ball variations at genuine measured violating material points."""
import numpy as np
from scipy.linalg import eigh

import r796_complete_sparse_position_operator as tree
import r802_native_grid_transfer as material
import r802_registered_position_and_all_six as position
import r802_whole_material_qualification as geometry


TAU=1./10.4
KMAX=10.4
FLIP=np.array([-1.,1.,1.])


def actual_material(job,phase,d,q,key,ref,report):
    if 'inherited_exact_R796' in report:
        oldkey=report['inherited_exact_R796']
        shell=job.reader.get('r796_actual_closed_shell_curvature_hull',oldkey,None)
        model=geometry.OriginalShell(job)
        spec,sample=model.field(phase,oldkey[1],'qualification',ref)
        e=sample['source']['ell'];s=sample['source']['sigma']
        rep=job.registration(phase,ref)
        ck=[phase,ref,job.level,job.array_id(e),job.array_id(s)]
        extra=job.p.get('r802_five_actual_position_columns_with_all_six_jets',ck,
                        lambda:position.columns(rep,e,s,phase))
        return shell,shell['annulus_jets'],shell['annulus_curvature'],shell['core_jets'],spec,sample,extra
    shell=job.p.get('r802_two_angular_halves_two_caps_all_original_pieces',key+[ref],None)
    spec,sample,extra=job.field(phase,d,'qualification',ref)
    return shell,shell['full_six'],shell['curvatures'],shell['core_six'],spec,sample,extra


def select(jets,k,report,core,shell):
    """At each observed extreme retain both principal frames, including their two bisectors."""
    nr,ns=jets.shape[1:3]
    points={};curves=[]
    for sign in (-1.,1.):
        signed=sign*k
        if np.max(signed)<=KMAX:continue
        i,j,_=np.unravel_index(np.argmax(signed),signed.shape)
        pid=int(i*ns+j)
        a,b,aa,ab,bb=jets[1:,i,j]
        normal=shell['N'][pid];T=np.stack((a,b))
        II=np.array([[normal@aa,normal@ab],[normal@ab,normal@bb]])
        eig,V=eigh(II,T@T.T)
        v,w=V[:,0],V[:,1]
        for label,direction in zip(('first','second','sum','difference'),
                                     (v,w,(v+w)/np.sqrt(2.),(v-w)/np.sqrt(2.)),strict=True):
            curves.append(dict(point=pid,sign=sign,v=direction,label=label,principal=eig))
        points[pid]=True
    hit=report.get('normal_witness') if 'inherited_exact_R796' in report else report['worst_pair']['witness']
    bad=report.get('violating_pairs',report.get('bad_pairs',0))
    pairs=[]
    if bad and hit is not None:
        i,j=map(int,hit)
        for a,b in ((i,j),(j,i)):
            points[a]=points[b]=True
            for sign in (-1.,1.):
                pairs.append(dict(first=a,second=b,sign=sign))
    right=nr*ns+int(np.prod(core.shape[1:3]))+1
    if 2*right>len(shell['P']):raise ValueError('incorrect original full-shell index map')
    data=[]
    for pid in sorted(points):
        rec=dict(pid=pid,point=shell['P'][pid],normal=shell['N'][pid],free=False)
        if pid<2*right and pid%right<nr*ns:
            loc=pid%right;r,c=divmod(loc,ns)
            side=1 if c<ns//2 else -1
            left=pid>=right;mirror=FLIP if left else np.ones(3)
            actual=jets[:,r,c].copy()*mirror
            if np.linalg.norm(actual[0]-rec['point'])>5.e-11:raise ValueError('different physical point at active shell index')
            a,b=actual[1:3]
            relative=float(np.dot(np.cross(a,b),rec['normal']))
            if relative==0.:raise ValueError('singular measured normal at active label')
            data.append(dict(**{**rec,'free':True},r=int(r),s=int(c%(ns//2)),angular_side=side,left=left,
                             relative_orientation=1. if relative>0 else -1.,jets=actual))
        else:data.append(rec)
    return dict(points=data,curvature=curves,normal_balls=pairs,original_report=report,
                uninfluenced_curvature=bool(report['curvature']>KMAX and not curves))


def transported_direction(local,spec,d,q,extra,side,left,lo,hi):
    old,new=position.split(q);n=len(old);count=hi-lo
    out=np.zeros((6,3,count))
    if lo<n:
        upto=min(hi,n);direction=np.zeros((n,upto-lo))
        direction[np.arange(lo,upto),np.arange(upto-lo)]=1.
        out[:,:,:upto-lo]=position.parent.evaluate(local,spec,d,old,True,direction)[:,0,0]
    if hi>n:
        begin=max(lo,n);arr=extra[:,0,0,:,begin-n:hi-n].copy()
        for j in range(begin,hi):
            if j-n>=3:arr[...,j-begin]*=side
        out[:,:,begin-lo:]=arr
    if side==-1:out*=position.AXES[None,:,None]
    if left:out*=FLIP[None,:,None]
    return out


def quantities(active,data,delta=None):
    dr=delta is not None
    results=[];rows=[]
    for c in active['curvature']:
        pid=c['point'];v=c['v'];sg=c['sign']
        jet,N=data[pid];T=v[0]*jet[1]+v[1]*jet[2]
        W=v[0]**2*jet[3]+2*v[0]*v[1]*jet[4]+v[1]**2*jet[5]
        g=T@T;h=N@W;results.append(sg*h/(KMAX*g)-1.)
        if dr:
            djet,dN=delta[pid]
            dt=v[0]*djet[1]+v[1]*djet[2]
            dw=v[0]**2*djet[3]+2*v[0]*v[1]*djet[4]+v[1]**2*djet[5]
            rows.append(sg*(W@dN+N@dw-2*(h/g)*(T@dt))/(KMAX*g))
    for c in active['normal_balls']:
        a,b=c['first'],c['second'];sg=c['sign']
        A,N=data[a];B,_=data[b];D=B[0]-A[0]
        results.append((2*TAU*sg*(N@D)-D@D-5.e-12)/(TAU*TAU))
        if dr:
            da,dn=delta[a];db,_=delta[b];dx=db[0]-da[0]
            rows.append((2*TAU*sg*(D@dn+N@dx)-2*(D@dx))/(TAU*TAU))
    return np.asarray(results),np.asarray(rows) if dr else None


def normal_derivative(j,N,dj):
    # For either actual orientation and for either reflected piece use
    # N dot dN=0 and a dot dN= -N dot da, b dot dN= -N dot db.
    tang=j[1:3];rhs=np.stack((N@dj[1],N@dj[2]))
    return -tang.T@np.linalg.solve(tang@tang.T,rhs)


def base_data(active):
    table={}
    for one in active['points']:
        j=one.get('jets')
        if j is None:
            j=np.zeros((6,3));j[0]=one['point']
        table[one['pid']]=(j,one['normal'])
    return table


def local_label(sample,extra,pt):
    r,s=pt['r'],pt['s']
    return material.sub(sample,np.array([r]),np.array([s])),extra[:,r:r+1,s:s+1]


def vary(active,base,spec,sample,extra,d,q,lo,hi):
    delta={}
    for pt in active['points']:
        i=pt['pid']
        if pt['free']:
            local,ext=local_label(sample,extra,pt)
            dj=transported_direction(local,spec,d,q,ext,pt['angular_side'],pt['left'],lo,hi)
            dn=normal_derivative(*base[i],dj)
        else:
            dj=np.zeros((6,3,hi-lo));dn=np.zeros((3,hi-lo))
        delta[i]=dj,dn
    raw,J=quantities(active,base,delta)
    return dict(raw=raw,rows=J,first=lo,stop=hi)


def actual_trials(active,base,spec,sample,extra,d,q,origin):
    data={}
    for pt in active['points']:
        idx=pt['pid']
        if not pt['free']:
            data[idx]=base[idx];continue
        local,ext=local_label(sample,extra,pt)
        side=pt['angular_side']
        j=position.evaluate(local,spec,d,q,ext,side,True)[:,0,0]
        if side==-1:
            j*=position.AXES;j[0,1:]+=2*origin
        if pt['left']:j*=FLIP
        normal=np.cross(j[1],j[2]);n=np.linalg.norm(normal)
        if n<=1.e-14:raise ArithmeticError('singular actual perturbed active normal')
        data[idx]=j,(pt['relative_orientation']/n)*normal
    return quantities(active,data)[0]


def active_operator(job,phase,d,q,key,report):
    kind='r802_all_retained_signed_geometry_rows_on_both_refinements'
    if job.p.filename(kind,key).exists():return job.p.get(kind,key,None)
    xs=[];ys=[];signs=[]
    for r,obs in enumerate(report['two_real_full_physical_shells'],1):
        shell,j,k,core,spec,sample,extra=actual_material(job,phase,d,q,key,r,obs)
        ident=key+[r]
        active=job.p.get('r802_two_principal_frames_and_both_ordered_normal_signs',ident,
                         lambda:select(j,k,obs,core,shell))
        if not (active['curvature'] or active['normal_balls']):continue
        base=base_data(active)
        margins=job.p.get('r802_original_signed_geometry_margins',ident,lambda:quantities(active,base)[0])
        origin=job.build.target(phase).origin
        actual=job.p.get('r802_original_active_actual_material_residual',ident,
                         lambda:actual_trials(active,base,spec,sample,extra,d,q,origin))
        if np.max(abs(actual-margins))>1.e-8*max(1.,float(np.max(abs(margins)))):
            raise ArithmeticError('different physical witness and source position representative')
        cols=[]
        for lo in range(0,len(q),64):
            hi=min(len(q),lo+64)
            c=job.p.get('r802_actual_six_jet_inequality_columns',ident+[lo,hi],
                        lambda:vary(active,base,spec,sample,extra,d,q,lo,hi))
            cols.append(c['rows'])
        J=np.hstack(cols)
        direction=np.cos(.617*np.arange(1,len(q)+1))+.005;direction/=np.linalg.norm(direction)
        jd=J@direction
        for step in (1.e-5,5.e-6):
            vals=[]
            for sg in (-1.,1.):
                vals.append(job.p.get('r802_actual_active_two_sided_direction',ident+[step,sg],
                                      lambda:actual_trials(active,base,spec,sample,extra,d,q+sg*step*direction,origin)))
            fd=(vals[1]-vals[0])/(2*step)
            err=float(np.max(abs(fd-jd))/max(1.,float(np.max(abs(jd)))))
            job.p.get('r802_active_direction_comparison',ident+[step],
                      lambda:dict(direction=direction,Jd=jd,finite_difference=fd,relative_error=err))
            if err>5.e-5:raise ArithmeticError('independent physical inequality derivative failed')
        # Negative signed margins are retained in the receipt. An inequality
        # that is strictly slack does not pull toward its opposite boundary.
        selected=margins>0.
        signs.append(dict(refinement=r,all_signed=margins,real_active=selected,all_J=J))
        if np.any(selected):
            xs.append(J[selected]);ys.append(margins[selected])
    if not xs:return job.p.get(kind,key,lambda:None)
    return job.p.get(kind,key,lambda:dict(rows=np.vstack(xs),residual=np.concatenate(ys),both_refinements=signs))


def merit(job,phase,d,q,values,physical):
    keep=[r for r in job.s['records'] if r['all_finite_physical']]
    allrec=[dict(phase=r['phase'],degree=r['degree'],q=r['q'],physical=r['actual_qualification']) for r in keep]
    allrec.append(dict(phase=phase,degree=d,q=job.array_id(q),physical=physical))
    common=geometry.old.common_ratios(allrec)
    D=common['common_D_upper'];ratios=[];every=True
    for v in physical['two_real_full_physical_shells']:
        if 'inherited_exact_R796' in v:
            ball=v['max_normal_excess'];traces=v['all_six_hard']+v['all_six_forced']+v['all_six_halfturn']
        else:
            ball=v['worst_pair']['worst']
            traces=np.r_[np.ravel(v['hard']),np.ravel(v['forced']),v['first_weld'],v['second_weld']]
        ratios.extend([v['metric']-1.e-6,v['curvature']/KMAX-1.,(ball-5.e-12)/(TAU*TAU),
                       float(np.max(traces))-1.e-6])
        every=every and v['finite_sample_gates']
    for row in common['checks']:
        ratios.extend([.2*D/row['held']-1.,.03*D/row['normal_radius']-1.])
        if row['actual_endpoint_support'] is not None:ratios.append((.3*D-row['actual_endpoint_support'])/.3)
    gram=max(v['maximum'] for v in values)
    return dict(maximum=max(0.,gram-1.e-7,*ratios),gram=gram,physical=max(0.,*ratios),
                qualified=bool(every and common['all_retained_pass'] and gram<=1.e-7),common=common)


def fitted_operator(job,phase,d,q,key,readings,physical):
    cached='r802_joint_untruncated_Gram_and_geometry_spectrum'
    if job.p.filename(cached,key).exists():return job.p.get(cached,key,None)
    allactive=active_operator(job,phase,d,q,key,physical)
    if allactive is None or not np.any(allactive['rows']):return None
    import r802_two_half_gram_operator as op
    embed=not np.any(q[-position.EXTRA:])
    finer=not embed and (readings[2]['maximum']>2*readings[0]['maximum'] or readings[0]['maximum']<2.e-7)
    purpose,ref,base=('validation',2,readings[2]) if finer else ('train',1,readings[0])
    spec,sample,ext=job.field(phase,d,purpose,ref)
    gkey=[phase,d,job.level,purpose,ref,job.array_id(q)]
    gram=op.factor(job.p,gkey,sample,spec,d,q,ext,base,job.engine,job.donor,embed)
    def combine():
        A=allactive['rows'];f=allactive['residual'];weight=np.sqrt(gram['rows']/len(f))
        extra=np.column_stack((A,f))*weight
        R=tree.triangular(np.vstack((gram['augmented_R'],extra)))
        res=tree.finalize(dict(columns=np.arange(len(q)),nrows=gram['rows']+len(f),R=R),len(q))
        res.update(positive_geometry_margins=f,signed_active_data=allactive['both_refinements'],
                   raw_Gram_rows=gram['rows'],geometry_row_weight=float(weight),original_Gram_key=gkey)
        return res
    return job.p.get(cached,key,combine)
