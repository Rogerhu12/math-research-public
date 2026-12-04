"""Recover two new plane curves by inversion of their exact coordinate ranges on each new radial metric."""
import json, sys, time, traceback
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import r938_construct_two_entire_polar_meridians_from_the_same_radius_by_solving_both_reachable_endpoint_coordinates as ar
import r938_close_both_real_polar_axis_positions_before_solving_the_two_shared_metric_moments as m


def plain(z):
    if isinstance(z,np.ndarray):return plain(z.tolist())
    if isinstance(z,np.generic):return z.item()
    if isinstance(z,dict):return {k:plain(v) for k,v in z.items()}
    if isinstance(z,(tuple,list)):return [plain(v) for v in z]
    return z


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['reachable_clock'];start=time.perf_counter_ns()
    doc=dict(status='entered',old_meridian_fits=0,old_clock_programs=0,old_frame_directions=0,clock_trials=0,
             full_pairs=0,finite_held_passes=0,accepted_pose_indices=[],runs=[],fine=[],objects=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,r):print(k,json.dumps(plain(r),allow_nan=False),flush=True)
    try:
        save();source=cfg['input_objects']['axis0'];path=tmp/source['name']
        if m.paid.info(path)!=source:raise ValueError('Shoulder endpoint source changed')
        with np.load(path) as f:
            H0=float(f['H']);Pj=float(f['Pj']);vj=float(f['vj']);ell=f['ell'].copy()
            angles=np.array([float(f['angle1'+str(i)]) for i in range(2)])
            dims=np.stack([f['positions'+str(i)] for i in range(2)])
        rz=np.column_stack((dims[:,0],H0-dims[:,1]))
        doc['hard']=dict(source=source,angles=angles,physical_radius_height=rz,Pj=Pj,vj=vj,ell=ell)
        poses=op['heights'];cache={};full=[];directions=np.stack((np.sin(angles),1-np.cos(angles)),axis=1)
        def geometry(H,fraction,control):
            D=np.column_stack((rz[:,0],H-rz[:,1]))
            B=5/H-op['shape_reserve']
            rem=D-directions/B
            floor=max(angles/B+np.linalg.norm(rem,axis=1))
            tmid=np.column_stack((np.cos(angles/2),np.sin(angles/2)))
            ceiling=min(angles/B+np.sum(rem*tmid,axis=1)/np.cos(angles/2))
            if ceiling<=floor:raise ValueError('Positive-turn meridian length interval is empty')
            R=floor+fraction*(ceiling-floor)
            width,split,edge,k0,ratio=control
            clock=ar.Radius(R,Pj,vj,k0,op['terminal_acceleration_slope'],width,split,edge)
            return D,B,R,clock,np.array([np.sqrt(k0*ratio),np.sqrt(k0/ratio)])
        def score(H,frac,control,grid,order,eps,add=False):
            D,B,R,clock,pole=geometry(H,frac,control)
            axes=[ar.Heading(clock,angle,d,pn,el,B,grid,order) for angle,d,pn,el in zip(angles,D,pole,ell)]
            if any(not a.valid for a in axes):
                return -5.,None
            gates=[a.window(eps) for a in axes];room=min(g['room'] for g in gates)
            if add:
                doc['clock_trials']+=1
                z=dict(H=H,B=B,R=R,frac=frac,control=list(control),room=room,windows=gates)
                doc['runs'].append(z)
                if room>=0:full.append(z)
            return room,(D,B,R,clock,pole,axes,gates)
        def recorded(H,frac,control):
            key=(float(H),float(frac),*map(float,control))
            if key in cache:return cache[key]
            try:
                r,_=score(H,frac,control,*op['work'],add=True)
            except ValueError:return -5.
            cache[key]=r;return r
        for H in poses:
            for frac in op['fractions']:
                for width in op['widths']:
                    for split,edge in op['shapes']:
                        recorded(H,frac,[width,split,edge,*op['polar_seed']])
        if not doc['runs']:raise ValueError('No radius satisfied the elementary positive turning bounds')
        doc['grid_count']=len(cache);doc['grid_feasible']=len(full)
        def best_all():
            return max(doc['runs'],key=lambda p:p['room'])
        emit('REACHABLE_CLOCK_GRID',dict(trials=doc['clock_trials'],positive_pairs=len(full),best=best_all()));save()
        # Search a few physically different acceleration widths and side masses; the
        # endpoint windows determine this search without another axis or frame LP.
        if not full:
            seeds=sorted(doc['runs'],key=lambda p:-p['room']);chosen=[]
            for z in seeds:
                if any(abs(z['H']-w['H'])<.009 and abs(z['control'][0]-w['control'][0])<.06 for w in chosen):continue
                chosen.append(z)
                if len(chosen)==op['polish_seeds']:break
            for j,z in enumerate(chosen):
                def loss(x):
                    H,frac,width,split,edge,k0,ratio=x
                    return -recorded(H,frac,[width,split,edge,k0,ratio])
                x=np.r_[z['H'],z['frac'],z['control']]
                bnd=np.array(op['bounds'])
                q=minimize(loss,x,method='Nelder-Mead',bounds=bnd,options=dict(maxfev=op['polish_limit'],
                    xatol=1e-5,fatol=3e-7,initial_simplex=np.vstack((x,np.clip(x+np.diag(op['physical_steps']),bnd[:,0],bnd[:,1])))))
                emit('REACHABLE_CLOCK_POLISH',dict(index=j,actual_unique_clocks=len(cache),room=-q.fun,new_physical_parameters=q.x,return_status=q.message))
                save()
                if full:break
        ranks=sorted(full or doc['runs'],key=lambda z:-z['room'])
        distinct=[]
        for z in ranks:
            if any(abs(z['H']-w['H'])<.007 and abs(z['frac']-w['frac'])<.07 and abs(z['control'][0]-w['control'][0])<.035 for w in distinct):continue
            distinct.append(z)
            if len(distinct)==op['fine_limit']:break
        for j,z in enumerate(distinct):
            H,frac,cs=z['H'],z['frac'],z['control']
            eps=op['work'][-1]
            room,trial=score(H,frac,cs,*op['fit'],eps)
            if trial is None:continue
            D,B,R,clock,pole,axes,gates=trial
            rec=dict(H=H,R=R,B=B,frac=frac,control=cs,finer_room=room,gates=gates,
                     sharp_unsmoothed_finite_windows=[a.window(0.) for a in axes],held=[])
            doc['fine'].append(rec)
            if room<0:
                emit('REACHABLE_CLOCK_NO_PAIR',dict(index=j,**rec));save();continue
            param=np.stack([a.fit(eps) for a in axes])
            doc['full_pairs']+=1
            f=out/('analytic-radius-and-both-monotone-heading-families-%d.npz'%j)
            np.savez_compressed(f,H=H,R=R,B=B,Pj=Pj,vj=vj,ell=ell,angles=angles,positions=D,polar_n=pole,control=cs,
                terminal_slope=op['terminal_acceleration_slope'],source=source['name'],root_parameters=param)
            rec['definition']=m.paid.info(f);doc['objects'].append(rec['definition'])
            for n,off,order in op['held']:
                # Hold the same physical clock and both root parameters fixed.
                independent=[ar.Heading(clock,angle,d,pn,el,B,n,order) for angle,d,pn,el in zip(angles,D,pole,ell)]
                ss=np.unique(np.r_[0.,R*(np.arange(n)+off)/n,R,clock.breaks])
                P,v,K=clock.evaluate(ss)
                tn=[a.physical(ss,p) for a,p in zip(independent,param)]
                theta=np.stack([v[0] for v in tn],axis=1);nr=np.stack([v[1] for v in tn],axis=1)
                pos=np.stack([a.positions(ss,p) for a,p in zip(independent,param)],axis=1)
                le=np.broadcast_to(ell,nr.shape).copy();np.divide(K[:,None],nr,out=le,where=nr>1e-13)
                if np.any(nr[1:-1]<=0):raise ValueError('A recovered meridian lost strict turning in its interior')
                q=m.quarter(ss/R,P,v,K,theta,pos,B)
                rr=pos[:,:,0];dz=H-pos[:,:,1]-op['origin_z'];h=rr*np.sin(theta)+dz*np.cos(theta)
                fr=rr*np.cos(theta)-dz*np.sin(theta)
                fn=out/('measured-two-coordinate-meridians-on-one-smooth-radius-%d-%d.npz'%(j,n))
                np.savez_compressed(fn,s=ss,P=P,P_rho=v,K=K,n=nr,ell=le,angles=theta,position=pos,quarter=q,root_parameters=param,
                    f=(rr*rr+dz*dz)/2,f_rho=fr,f_rhorho=1-h*nr,f_uu=P[:,None]**2*(1-h*le)-P[:,None]*v[:,None]*fr)
                item=dict(stations=len(ss),order=order,endpoint_error=np.max(abs(pos[-1]-D),axis=1),heading_error=theta[-1]-angles,
                          radius_end_error=[P[-1]-Pj,v[-1]+vj],max_n=np.max(nr,axis=0),max_ell=np.max(le,axis=0),K_range=[min(K),max(K)],
                          four_quarter=np.max(q,axis=1),peaks_s=ss[1:][np.argmax(q,axis=1)],quarter_at_rim=q[:,-1],
                          max_Gauss_product_error=np.max(abs(nr*le-K[:,None])),object=m.paid.info(fn))
                rec['held'].append(item);doc['objects'].append(item['object'])
            ok=all(max(v['four_quarter'])<0 and max(v['endpoint_error'])<op['endpoint_tolerance'] and
                       max(max(v['max_n']),max(v['max_ell']))<=B+1e-6 for v in rec['held'])
            rec['all_finite_shape_and_frame_tests_passed']=bool(ok)
            if ok:doc['finite_held_passes']+=1;doc['accepted_pose_indices'].append(j)
            emit('REACHABLE_CLOCK_REAL_PAIR',dict(index=j,**rec));save()
        doc['status']='complete'
        doc['scope']='Analytic mass and centroid give the radial moments. The smooth averaged heading windows contain the reported finite root maps. Held quadratures reuse the roots without refitting either position. This is an axis-only construction on finite native shoulder data. Failed radius samples impose no exclusion on other positive metrics or other curves.'
        save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:
        emit('REACHABLE_CLOCK_FINAL',{k:v for k,v in doc.items() if k in ('status','inner_ns','clock_trials','full_pairs','finite_held_passes','error')})
if __name__=='__main__':main()
