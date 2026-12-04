"""Test three positive heading masses on each true polar axis before paying for a common clock."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_close_two_registered_polar_meridians_by_three_positive_heading_moments_and_test_every_common_radius as z
m=z.m
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_axis_constructions=0,new_dual_tests=0,new_anchored_clocks=0,
        new_radius_programs=0,old_uniform_speed_programs=0,old_7304_window_scan=0,old_spatial_fits=0,models=[])
    def write():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(m.d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,rec):print(tag,json.dumps(m.d.old.spatial.plain(rec),allow_nan=False),flush=True)
    try:
        write();opt=cfg['concentrated_axes'];paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in paths.items():
            if m.paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Wrong original shoulder or selected pole')
        with np.load(paths['state']) as f:ruling=m.paid.NativeRuling.restore(f)
        with np.load(paths['newclock']) as f:F=m.d.Disk(ruling,cfg['disk'],f);src=f['parameters'].copy()
        oldR=float(F.clock(src,[0])[0]);oldH=F.opt['initial_pole_height']+src[-1]
        with np.load(paths['native']) as f:cloud=f['X'][::32],f['N'][::32]
        E=np.eye(3)[:2];end=F.true(F.collar,np.array([0.,np.pi/2]));N=m.d.old.frame(end)[:,:,2]
        ell=-m.d.old.dot(N,end[0,2])/F.pj**2
        theta=np.arctan2(m.prior.gates.unit(end[1,0])[:,2],-m.d.old.dot(m.prior.gates.unit(end[1,0]),E))%(2*np.pi)
        r=m.d.old.dot(end[0,0],E);z0=end[0,0,:,2]
        if np.min(ell)<=0 or np.any(theta<=0) or np.any(theta>=np.pi):raise ValueError('Wrong orientation of actual right end')
        for idx,plan in enumerate(opt['cases']):
            H=oldH if plan['H']=='stored' else plan['H'];B=plan['B'];pos=np.column_stack((r,H-z0))
            base=np.stack((np.sin(theta),1-np.cos(theta)),axis=1)/B
            rest=pos-base;half=np.stack((np.cos(theta/2),np.sin(theta/2)),axis=1)
            floor=np.max(theta/B+np.linalg.norm(rest,axis=1));ceiling=np.min(theta/B+np.sum(half*rest,axis=1)/np.cos(theta/2))
            R=oldR if plan['H']=='stored' else floor+plan['fraction']*(ceiling-floor)
            rec=dict(case=idx,H=H,B=B,R=R,L=R+F.collar,allowable_R=[floor,ceiling],margins=[R-floor,ceiling-R],
                true_angles=theta,positions=pos,end_ell=ell,design=plan,axes=[])
            doc['models'].append(rec);emit('POSITIVE_ARC_ROOM',{k:v for k,v in rec.items() if k!='axes'});write()
            if not floor<R<ceiling:continue
            axes=[];save={};ratio=np.sqrt(theta[1]*ell[1]/(theta[0]*ell[0]))
            for j in range(2):
                a=z.build_axis(theta[j],pos[j],R,B,plan['end0']*(1 if j==0 else ratio),plan['polars'][j],opt['scales'])
                doc['new_axis_constructions']+=1
                if a[0] is None:
                    rec['axes'].append(dict(axis=j,all_widths_unresolved=a[1]));emit('POSITIVE_ARC_FAILURE',rec['axes'][-1]);break
                C,b,base,w,bb,rr=a;axes.append(a);rec['axes'].append(rr)
                save.update({k+str(j):v for k,v in dict(nodes=C.nodes,excess_speed=b,base=base,waves=w,
                    lower_numerators=[str(q.numerator) for q,_ in bb],lower_denominators=[str(q.denominator) for q,_ in bb],
                    upper_numerators=[str(q.numerator) for _,q in bb],upper_denominators=[str(q.denominator) for _,q in bb]).items()})
                emit('POSITIVE_ARC_AXIS',dict(case=idx,axis=j,**rr));write()
            if len(axes)!=2:continue
            curves=[v[0] for v in axes];b=[v[1] for v in axes]
            x=np.unique(np.r_[0.,(np.arange(531)+.317)/531,1.]);data=m.measures(curves,b,R,x,26)
            xs=[[0,0,H]];ns=[[0,0,1]]
            for j,d in enumerate(data):
                th=d['theta'][1:];rr,dd=d['position'][1:].T
                for sign in (-1,1):
                    er=E[j]*sign
                    xs.extend(rr[:,None]*er+(H-dd[:,None])*[0,0,1]);ns.extend(np.sin(th[:,None])*er+np.cos(th[:,None])*[0,0,1])
            xw=np.vstack((xs,cloud[0]));nw=np.vstack((ns,cloud[1]));refl=np.array([1.,1.,-1.])
            ball=m.d.old.spatial.balls(np.vstack((xw,xw*refl)),np.vstack((nw,nw*refl)),H/5,24)
            fn=out/('positive-closed-meridians-and-both-true-speed-definitions-%d.npz'%idx)
            np.savez_compressed(fn,**save,R=R,H=H,B=B,Pj=F.pj,vj=F.v,theta=theta,position=pos,ell=ell,
                x=x,arclength=R*x,theta_at_rho=np.stack([d['theta'] for d in data]),axes=np.stack([d['position'] for d in data]),
                n=np.stack([d['n'] for d in data]))
            rec.update(physical=m.paid.info(fn),sampled_balls=ball,ball_radius=H/5)
            rec['any_positive_clock']=z.dual(axes,R,F.pj,F.v,np.nextafter(5/H,np.inf),opt['dual_stations']);doc['new_dual_tests']+=1
            emit('POSITIVE_AXIS_ALL_CLOCK',{k:rec[k] for k in ('case','physical','sampled_balls','ball_radius','any_positive_clock')});write()
            if rec['any_positive_clock']['positive']:continue
            rec['switch_profiles']=[]
            for grid in opt['switch_grids']:
                branch,fields=z.anchored_clocks(axes,R,F.pj,F.v,ell,B,grid,opt['switch_width'])
                doc['new_anchored_clocks']+=1;branch.update(grid=grid)
                if fields is not None:
                    p=out/('physical-common-switch-radius-%d-%d.npz'%(idx,grid));np.savez_compressed(p,**fields,source=fn.name)
                    branch['definition']=m.paid.info(p)
                    dd=m.measures(curves,b,R,fields['x'],27)
                    qp=m.quarter(fields['x'],fields['P'],fields['P_rho'],fields['K'],np.stack([s['theta'] for s in dd],axis=1),np.stack([s['position'] for s in dd],axis=1),B)
                    branch['four_quarter_peaks']=qp.max(axis=1)
                rec['switch_profiles'].append(branch);emit('POSITIVE_AXIS_SWITCH',branch);write()
            rec['polynomials']=[]
            for q in opt['degrees']:
                gx=np.linspace(0,1,193);k,res=m.clock_program(q,R,F.pj,F.v,curves,b,ell,B,gx,19);doc['new_radius_programs']+=1
                res.update(degree=q,case=idx)
                if k is not None:
                    xx=np.unique(np.r_[0.,(np.arange(431)+.713)/431,1.]);arr,rd=m.read_pair(curves,b,R,k,H,F,B,ell,xx,31,cloud)
                    p=out/('common-radius-and-held-closed-polar-scalar-jets-%d-%d.npz'%(idx,q));np.savez_compressed(p,**arr,k=k,source=fn.name)
                    res.update(held=rd,definition=m.paid.info(p))
                rec['polynomials'].append(res);emit('POSITIVE_AXIS_POLYNOMIAL',res);write()
        doc['status']='complete';doc['scope']='Positive Cramer enclosures define real closed curves for the adopted dyadic physical endpoint data and turning angles. An outward weak Wronskian excess over zero excludes every common concave radius within the specified endpoint data and curvature ceiling for those curves. Other speed fields, including other choices inside their angle cones, are separate candidates. Switch profiles use midpoint integrators and their independently reconstructed grids. Interval bounds do not propagate through the earlier finite native shoulder solver.';write()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());write();raise
    finally:emit('POSITIVE_AXIS_FINAL',{k:doc[k] for k in ('status','inner_ns','new_axis_constructions','new_dual_tests','new_anchored_clocks','new_radius_programs','error') if k in doc})
if __name__=='__main__':main()
