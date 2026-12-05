"""Replace both excluded polar heights and compare physical paths, area, and full registered material tensors."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from numpy.polynomial.legendre import leggauss
import r939_join_two_new_spindle_heights_to_the_widening_shoulders_by_multiple_convex_center_sections_with_independent_curvature_jumps as model
import r939_register_a_complete_spatial_metric_to_a_fixed_induced_metric_by_positive_sparse_two_dimensional_spline_flows as flow
import r939_build_five_physical_polar_spheres_from_their_two_true_inner_center_collars_and_measure_the_actual_outer_metric as saved
import r939_compare_the_two_actual_medial_center_spheres_by_their_complete_registered_annular_areas_and_shortest_hard_label_chains as paths

center=model.cm.center
old=saved.old
PER=2*np.pi

def physical(w,x,u,fields=(),derivative=False):
    J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    for f in reversed(fields):
        x,u,D=f.read(x,u);J=J@D
    chart=w.p.chart(x,u+w.p.t*np.pi/2)
    Z,alpha=chart[:,0]
    J=J@chart[:,1:].transpose(2,1,0)
    H=w.support(Z,alpha);F=center.outer(H,Z,alpha,w.p.r)
    T=J@F['T'];F.update(g=T@T.transpose(0,2,1),material_frame=T,J=J,Z=Z,phi=alpha)
    if not derivative:return F
    n=9*w.nseg;V=np.zeros((6,len(Z),n))
    for k in range(w.nseg):
        a=(Z>w.z[k])&(Z<w.z[k+1])
        if a.any():V[:,a,9*k:9*k+9]=w.bump(Z[a],alpha[a],k)
    p=H[1];a=np.hypot(1,p);r=w.p.r;dp=V[1]
    dturn=V[2]/a[:,None]**3-(3*H[2]*p/a**5)[:,None]*dp
    du=V[4]/a[:,None]**3-(3*H[4]*p/a**5)[:,None]*dp
    nvec=np.column_stack((np.cos(alpha),np.sin(alpha),0*alpha));e=np.c_[-nvec[:,1],nvec[:,0],0*alpha]
    tilt=p[:,None]*nvec;tilt[:,2]=1.
    mul=lambda a,b:a[:,:,None]*b[:,None,:]
    dT=mul(nvec,(1-r*F['upper_turn'])[:,None]*dp)-r*mul(tilt,dturn)+mul(e,V[4])
    dU=mul(e,V[5]-(r*p/a**3)[:,None]*dp)-r*mul(tilt,du)-r*mul(nvec,(H[4]/a**3)[:,None]*dp)
    dT=np.einsum('nij,njkd->nikd',J,np.stack((dT,dU),axis=1))
    dg=np.einsum('nikd,njk->nijd',dT,T)
    F.update(dg=dg+dg.swapaxes(1,2),dturn=dturn)
    return F

def angular_grid(w,nr,na,phase):
    z=w.z[0]+(np.arange(nr)+phase)*(w.z[-1]-w.z[0])/nr
    detail=w.smooth[0]*np.array([-2.7,-1.75,-.92,-.62,-.27,0,.26,.58,.93,1.56,2.8])
    z=np.unique(np.r_[z,(w.z[:,None]+detail).ravel()])
    p=np.unique(np.r_[np.pi*np.arange(4)/2,PER*(np.arange(na)+.707*phase)/na])
    Z,U=np.meshgrid(z,p,indexing='ij')
    return Z.ravel(),U.ravel()

def geometry(w,layout,hardcloud=None):
    z,u=angular_grid(w,*layout);H=w.support(z,u)
    F=center.outer(H,z,u,w.p.r)
    K=abs(F['K']);j,k=np.unravel_index(np.argmax(K),K.shape)
    row=dict(turn=F['upper_turn'].max(),min_turn=F['upper_turn'].min(),double_order=F['double_z_order'].min(),
             curvature=K[j,k],curvature_site=[z[j],u[j]],rho=H[5].min(),D=2*np.linalg.norm(F['X'],axis=1).max(),
             width=abs(F['X'][:,1]).max(),punctured_area=float(np.min(np.linalg.det(F['I']))))
    if hardcloud is not None:row['cloud']=old.geometry_cloud(hardcloud,F)
    return row

def footprint(w,na,ng):
    p=w.p;nodes,weights=leggauss(ng);u=(np.arange(na)+.387)*PER/na
    l0,l1,ext=paths.hard_area(p,u,((nodes+1)/2,weights/2))
    radii=[]
    for z in (p.lo,p.hi):
        H=w.support(np.full_like(u,z),u);v=H[1]/np.hypot(1,H[1])
        radii.append(np.mean(p.r*H[5]*np.arctan(H[1])+p.r*p.r*v))
    breaks=np.unique(np.clip(np.r_[np.linspace(p.lo,p.hi,19),w.z,
        (w.z[:,None]+np.r_[-w.smooth[1],-2*w.smooth[0],-w.smooth[0],w.smooth[0],2*w.smooth[0],w.smooth[1]]).ravel()],p.lo,p.hi))
    area=signed=0.
    for z0,z1 in zip(breaks[:-1],breaks[1:]):
        zz=z0+(z1-z0)*(nodes+1)/2
        zz,uu=np.meshgrid(zz,u,indexing='ij')
        H=w.support(zz.ravel(),uu.ravel()).reshape(6,ng,na)
        h,v,k,y,m,rho=H;a=np.hypot(1.,v)
        d=a*rho+p.r*(1+v*np.arctan(v))
        e=a*rho+p.r*(1+(m*m-rho*k)/a**2)-p.r**2*k/a**3
        area+=np.sum(weights*d.mean(axis=1))*(z1-z0)/2
        signed+=np.sum(weights*e.mean(axis=1))*(z1-z0)/2
    return dict(total=l0+l1+PER*(area+radii[0]-radii[1]),direct=l0+l1+PER*signed,hard=[l0,l1],hard_limits=ext)

def mirrors(w,ng):
    p=w.p;u=np.array([0.,np.pi/2]);r=p.r
    A=p.raw.left.raw(0*u+p.lower_material,u);B=p.raw.right.intrinsic(0*u,u)
    _,zl,_,_=center.inward(A,r);_,zr,_,_=center.inward(B,r)
    n,wt=leggauss(ng);summary=[]
    for j in range(2):
        z0=zl[0,j];z1=zr[0,j]
        cut=np.unique(np.clip(np.r_[z0,z1,np.linspace(z0,z1,31),w.z,
            (w.z[:,None]+np.array([-w.smooth[1],-2*w.smooth[0],-w.smooth[0],w.smooth[0],2*w.smooth[0],w.smooth[1]])).ravel()],z0,z1))
        z=(cut[:-1,None]+(n+1)*np.diff(cut)[:,None]/2).ravel()
        q=(np.diff(cut)[:,None]*wt/2).ravel()
        V=w.support(z,np.full_like(z,u[j]));den=np.hypot(1.,V[1]);order=1-r*V[2]/den**3
        length=(q@(den*abs(order)))
        D=B[0,j]-A[0,j];d=np.linalg.norm(D);e=D/d
        # Endpoint tangent rays are fixed in the mirror. A shortest surface curve may instead use the whole tangent plane.
        normal=np.cross(np.stack((A[2,j],B[2,j])),np.stack((A[1,j],B[1,j])))
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        turns=np.arcsin(np.clip(abs(normal@e),0,1))
        loss=np.sum(r*(turns-np.sin(turns))) if d>=r*sum(turns) else 0
        summary.append(dict(length=length,zrise=D[2],chord=d,charge=loss,min_outer_order=order.min(),endpoints=[A[0,j],B[0,j]]))
    return summary

def geometric_score(g,p):
    return (16*max(0.,g['turn']-1.38)+6*max(0.,g['curvature']-2.77)+45*max(0.,g['D']-3.595)
            +65*(p.t==0)*max(0.,g['width']-.625)+100*max(0.,.001-g['rho']))

def save_state(w,fields,out,name):
    other=dict(stops=w.stops,heights=w.z,smoothing=w.smooth,cap=[w.p.raw.S,w.p.raw.alpha,w.p.raw.right.h,w.p.raw.right.H],
               shoulder=w.p.lower_material,controls=w.coeff,extra=w.extra)
    for j,f in enumerate(fields):other[f'map_{j}']=f.c
    np.savez_compressed(out/name,**other)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());files=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['new_endpoints'];book=dict(rows=[],status='started');start=time.perf_counter_ns()
    def emit(group,row):
        book['rows'].append(dict(kind=group,**row))
        (out/'summary.tmp').write_text(json.dumps(book,default=old.convert,allow_nan=False)+'\n')
        (out/'summary.tmp').replace(out/'summary.json')
        print('SHIFTED_POLAR_FAMILY',group,json.dumps(row,default=old.convert,allow_nan=False),flush=True)
    shoulders=[];low_clouds=[]
    for meta in cfg['hard_inputs']:
        with np.load(files/meta['name']) as d:
            shoulders.append(model.hard.NativeShoulder(d))
            cap=d['cap'];S=cap[0]/cap[1];alpha=cap[1]*cap[2]
            cut=d['hardX'][:,2]<.53
            low_clouds.append((d['hardX'][cut],d['hardN'][cut]))
    def make(i,h,H):
        pair=model.Pair(shoulders[i],S,alpha,i/4,h,H,opt['r'])
        choices=[]
        for k,mode in enumerate(opt['profiles']):
            W=model.Sections(pair,opt,opt['stops']);rec=W.fit(opt,mode)
            basefile=f'new-height-{i}-{int(round(1000*H))}-profile-{k}.npz'
            save_state(W,[],out,basefile)
            try:
                g=geometry(W,opt['coarse']);m=mirrors(W,opt['mirror_order']);a=footprint(W,*opt['area_select'])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:
                emit('candidate_failed',dict(index=i,h=h,H=H,mode=k,lp=rec,error=str(error),file=basefile))
                continue
            row=dict(index=i,h=h,H=H,mode=k,lp=rec,geometry=g,meridians=m,area=a,file=basefile)
            emit('candidate',row)
            choices.append((W,row))
        return choices
    endpoint=[]
    for i,h,key in ((0,opt['h'][0],'initial_heights'),(4,opt['h'][1],'terminal_heights')):
        candidates=[]
        for H in opt[key]:candidates.extend(make(i,h,H))
        endpoint.append(candidates)
    def losses(a,b):
        return [max((b['meridians'][1-j]['chord']+b['meridians'][1-j]['charge'])/a['meridians'][j]['length'] for j in range(2)),
                max((a['meridians'][1-j]['chord']+a['meridians'][1-j]['charge'])/b['meridians'][j]['length'] for j in range(2))]
    tested=[]
    for j,(w,a) in enumerate(endpoint[0]):
        for k,(v,b) in enumerate(endpoint[1]):
            ratio=losses(a,b);area=abs(np.log(b['area']['total']/a['area']['total']))
            cost=geometric_score(a['geometry'],w.p)+geometric_score(b['geometry'],v.p)+9*max(0,max(ratio)-1)+4*area
            tested.append((cost,j,k,ratio,area))
    top=min(tested)
    emit('two_sided_choice',dict(chosen=top,all_combinations=tested))
    w0,row0=endpoint[0][top[1]];w1,row1=endpoint[1][top[2]]
    schedule=model.schedule(shoulders,S,alpha,*opt['h'],row0['H'],row1['H'],opt['r'])
    worlds=[w0]
    for i in range(1,4):
        h,H,target,err=schedule[i];t=i/4;goal=(1-t)*row0['area']['total']+t*row1['area']['total']
        choices=make(i,h,H)
        chosen=min(choices,key=lambda y:geometric_score(y[1]['geometry'],y[0].p)+4*abs(np.log(y[1]['area']['total']/goal)))
        worlds.append(chosen[0])
        emit('intermediate',dict(index=i,selected=chosen[1]['mode'],target_weak_difference=target,schedule_error=err,target_area=goal))
    worlds.append(w1)
    maps=[[] for _ in worlds]
    for i,w in enumerate(worlds):save_state(w,[],out,f'shifted-polar-base-{i}.npz')
    x,u=old.layout(*opt['training']);G=physical(worlds[0],x,u)['g']
    for sweep in range(opt['steps']):
        for i,w in enumerate(worlds[1:],1):
            current=physical(w,x,u,maps[i],True);before=flow.measure(G,current['g']);base=w.extra.copy()
            geo=geometry(w,opt['guard']);indices=np.argsort(current['upper_turn'])[-48:]
            gr=2.4*current['dturn'][indices];er=2.4*np.maximum(0.,current['upper_turn'][indices]-1.34)
            f,delta,proposal=flow.direction(lambda x,u:physical(w,x,u)['g'],maps[i],G,x,u,*opt['flow_size'],opt['flow'],
                                            spatial=current['dg'],physical_guards=(gr,er))
            fc=f.c.copy();delta=delta.reshape(w.extra.shape)
            step=min(1.,.020/max(1.e-16,np.max(abs(delta))));delta*=step;fc*=step
            trials=[];best=None
            for rate in opt['rates']:
                f.c=rate*fc;w.extra=base+rate*delta
                try:
                    new=flow.measure(G,physical(w,x,u,maps[i]+[f])['g']);g=geometry(w,opt['guard'])
                    v0=before['sup_log']+.7*before['rms_log'];v1=new['sup_log']+.7*new['rms_log']
                    good=v1<v0-2e-6 and geometric_score(g,w.p)<=geometric_score(geo,w.p)+.00002
                    trials.append(dict(rate=rate,metric=new,geom=g,accepted=good))
                    if good and (best is None or v1<best[0]):best=(v1,rate)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:trials.append(dict(rate=rate,error=str(e)))
            rate=0. if best is None else best[1]
            w.extra=base+rate*delta
            if best is not None:
                f.c=rate*fc;maps[i].append(f)
            emit('combined_shape_and_labels',dict(index=i,sweep=sweep,proposal=proposal,initial=before,initial_geometry=geo,trials=trials,rate=rate))
            save_state(w,maps[i],out,f'shifted-polar-final-{i}.npz')
    for j,layout in enumerate(opt['held']):
        x,u=old.layout(*layout);G=physical(worlds[0],x,u)['g'];names=[]
        for i,w in enumerate(worlds):
            F=physical(w,x,u,maps[i]);p=w.p
            a,n=low_clouds[i];mask=a[:,2]-p.r*n[:,2]<=p.lo
            zz,pp=np.meshgrid(np.linspace(p.hi,p.raw.right.H-p.r-.0002,17),PER*np.arange(163)/163,indexing='ij')
            zh,ah=zz.ravel(),pp.ravel()
            core=center.outer(p.right.section(zh,ah),zh,ah,p.r)
            hh=SimpleNamespace(hardX=np.r_[a[mask],core['X'],[[0,0,p.raw.right.H]]],hardN=np.r_[n[mask],core['N'],[[0,0,1.]]])
            g=geometry(w,opt['held_geometry'][j],hh)
            name=f'shifted-world-{j}-{i}.npz';np.savez_compressed(out/name,x=x,u=u,X=F['X'],N=F['N'],I=F['g'],I0=G,tangents=F['material_frame'],principal=F['K'],support=F['H'],center=F['center'],Z=F['Z'],angle=F['phi'])
            names.append(name)
            emit('held',dict(index=i,layout=j,metric=flow.measure(G,F['g']),geometry=g,meridians=mirrors(w,opt['mirror_order']+2*j),
                         annulus_area=footprint(w,*opt['area_held'][j]),hard=p.anchor,file=name,minimum_chart_jacobian=np.linalg.det(F['J']).min()))
        graphs=[paths.load_graph(out/n,opt['r'],opt['neighbors']) for n in (names[0],names[-1])]
        for source in (0,1):
            emit('complete_hard_paths',dict(layout=j,source=source,tests=paths.compare(graphs[source],graphs[1-source],opt['r'])))
    book.update(status='completed',inner_ns=time.perf_counter_ns()-start)
    emit('complete',dict(files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
