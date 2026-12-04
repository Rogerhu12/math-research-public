"""Continue the best physically closed endpoint pair with meridian acceleration directions of exactly zero mass and first moment."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import r938_construct_two_entire_polar_meridians_from_the_same_radius_by_solving_both_reachable_endpoint_coordinates as a
import r938_close_both_real_polar_axis_positions_before_solving_the_two_shared_metric_moments as m


class Redistribution(a.Radius):
    def __init__(self,base,parameters):
        self.__dict__.update(base.__dict__)
        w,edge,gamma,left,right,ratio=parameters
        # The secondary left and right densities can have different widths. Their
        # positive masses leave the original acceleration's centroid unchanged.
        c=self.center;R=self.R;ratio=float(ratio)
        p=right/(left+right)
        self.parts=[(1-gamma,c,w*R,edge),(gamma*p,c-left*R,w*R*ratio,edge),
                    (gamma*(1-p),c+right*R,w*R/ratio,edge)]
        self.parts=[z for z in self.parts if z[0]>0]
        if any(not 0<c-h<c+h<R for _,c,h,_ in self.parts):raise ValueError('Adjustment reached the fixed end curvature jets')
        self.breaks=np.unique([0.,self.dp,R-self.dt,R]+[c+r for _,c,h,e in self.parts for r in (-h,-h*(1-e),h*(1-e),h)])

    def evaluate(self,s):
        s=np.asarray(s,dtype=float);mu,mass,moment=self.base(s)
        for weight,c,h,e in self.parts:
            v,b,i=a.plateau(s,c,h,e);weight*=self.mass;mu+=weight*v;mass+=weight*b;moment+=weight*i
        p=s*(1-mass)+moment;K=np.full_like(s,self.K0);np.divide(mu,p,out=K,where=s>0)
        return p,1-mass,K


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);op=cfg['redistribution']
    start=time.perf_counter_ns();report=dict(status='entered',old_radii=0,old_endpoint_solves=0,new_profiles=[],held=[])
    plain=m.d.old.spatial.plain
    def emit(tag,x):print(tag,json.dumps(plain(x),allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(report),allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save()
        def restore(key):
            src=cfg['input_objects'][key];p=tmp/src['name']
            if m.paid.info(p)!=src:raise ValueError('Stored physical meridians changed')
            return np.load(p)
        with restore('definition') as f:
            H,R,B,Pj,vj,ts=[float(f[k]) for k in ('H','R','B','Pj','vj','terminal_slope')];ell=f['ell'];theta=f['angles']
            D=f['positions'];pole=f['polar_n'];cs=f['control'];params=f['root_parameters'];eps=float(params[0,-1])
        with restore('previous_held') as f:
            old_peak=np.max(f['quarter'],axis=1);peak_sites=f['s'][1:][np.argmax(f['quarter'],axis=1)]
        origin=np.array([cs[0],cs[2],0.,.05,.07,1.]);bounds=np.array(op['bounds'])
        base=a.Radius(R,Pj,vj,cs[3],ts,cs[0],cs[1],cs[2])
        report['source_read']=dict(quarter=old_peak,frozen_H=H,frozen_R=R,peak_sites=peak_sites,definitions=cfg['input_objects'])
        cache={};good=[];held_candidates=[]
        def one(x,grid,rays,order,offset,roots=None):
            radius=Redistribution(base,x)
            axes=[a.Heading(radius,angle,d,n,l,B,grid,order) for angle,d,n,l in zip(theta,D,pole,ell)]
            if any(not v.valid for v in axes):return dict(physical_score=4.,failure='rate budget'),None
            gates=[v.window(eps) for v in axes];room=min(g['room'] for g in gates)
            if room<0:return dict(physical_score=2+80*(-room),room=room,gates=gates),None
            use=np.stack([v.fit(eps) for v in axes]) if roots is None else roots
            focus=np.r_[peak_sites[1:],np.linspace(.43*R,.60*R,39)]
            stations=np.unique(np.r_[0.,R*(np.arange(rays)+offset)/rays,R,radius.breaks,focus])
            P,v,K=radius.evaluate(stations);phi=[];n=[];pos=[]
            for ax,root in zip(axes,use):
                th,nr=ax.physical(stations,root)
                phi.append(th);n.append(nr);pos.append(ax.positions(stations,root))
            phi=np.stack(phi,axis=1);n=np.stack(n,axis=1);pos=np.stack(pos,axis=1);le=np.broadcast_to(ell,n.shape).copy()
            np.divide(K[:,None],n,out=le,where=n>1e-13)
            q=m.quarter(stations/R,P,v,K,phi,pos,B)
            # Quarter tests have a physical scale; the tiny near-pole chord clearance
            # alone must not mask positive frame failure or select between safe frames.
            shape=max(np.max(n),np.max(le))-B
            score=max(float(np.max(q[1:])),float(np.max(q[0])),float(shape-op['shape_slack_for_ranking']))
            ans=dict(physical_score=score,room=room,max_quarter=np.max(q,axis=1),peak_locations=stations[1:][np.argmax(q,axis=1)],
                     shape_peaks=np.maximum(np.max(n,axis=0),np.max(le,axis=0)),K_range=[min(K),max(K)],
                     all_endpoint_errors=np.max(abs(pos[-1]-D),axis=1),radius_moments=[P[-1]-Pj,v[-1]+vj],
                     signed_rim_frames=q[:,-1],root_parameters=use)
            return ans,dict(s=stations,P=P,P_rho=v,K=K,n=n,ell=le,theta=phi,pos=pos,quarter=q,root_parameters=use)
        def actual(x,stage):
            x=np.clip(x,bounds[:,0],bounds[:,1])
            if np.max(abs(x-origin))<2e-12:return dict(physical_score=float(max(old_peak)),max_quarter=old_peak)
            key=tuple(np.round(x,10))
            if key in cache:return cache[key]
            try:r,_=one(x,*op['work'])
            except (RuntimeError,ValueError) as e:r=dict(physical_score=4.,failure=repr(e))
            rec=dict(stage=stage,controls=x.copy(),**r);cache[key]=rec
            report['new_profiles'].append(rec)
            if 'max_quarter' in rec:good.append(rec)
            return rec
        for delta in op['directions']:
            actual(origin+np.array(delta),'mass_and_centroid_preserving')
        def merit(z):return z['physical_score']
        if not good or min(map(merit,good))>=op['working_target']:
            seeds=sorted(good,key=merit)[:op['new_simplexes']]
            if not seeds:seeds=[dict(controls=origin)]
            for j,seed in enumerate(seeds):
                x=seed['controls'];inc=np.diag(op['simplex_widths'])
                direction=np.where(x>np.mean(bounds,axis=1),-1.,1.)
                q=minimize(lambda z:actual(z,'local_shape_simplex')['physical_score'],x,method='Nelder-Mead',
                    bounds=bounds,options=dict(maxfev=op['local_budget'],xatol=.0002,fatol=.00015,
                    initial_simplex=np.vstack((x,np.clip(x+inc*direction,bounds[:,0],bounds[:,1])))))
                if good and min(map(merit,good))<op['working_target']:break
        if good:
            for rec in sorted(good,key=merit):
                x=np.asarray(rec['controls'])
                if any(np.max(abs(x-y)/(bounds[:,1]-bounds[:,0]))<.022 for y in held_candidates):continue
                held_candidates.append(x)
                if len(held_candidates)>=op['held_limit']:break
        top=sorted(good,key=merit)[:3]
        emit('TWO_MOMENT_SHAPE_RESPONSE',dict(new_clocks=len(cache),true_closed=len(good),best=top));save()
        for i,x in enumerate(held_candidates):
            ref,field=one(x,*op['fit'])
            if field is None:continue
            root=field['root_parameters'];rads=Redistribution(base,x)
            item=dict(controls=x,fit=ref,held=[]);report['held'].append(item)
            df=out/('radius-by-two-conserved-moments-and-its-reached-meridian-functions-%d.npz'%i)
            np.savez_compressed(df,H=H,R=R,B=B,Pj=Pj,vj=vj,terminal_slope=ts,pole_n=pole,angles=theta,ell=ell,D=D,
                base_controls=cs,redistribution=x,weights_and_centroids=np.array(rads.parts),root_parameters=root)
            item['definition']=m.paid.info(df)
            for grid,rays,order,offset in op['held']:
                rd,data=one(x,grid,rays,order,offset,root)
                if data is None:item['held'].append(rd);continue
                ss=data['s'];rr=data['pos'][:,:,0];z=H-data['pos'][:,:,1]-op['origin_z'];t=data['theta'];n=data['n'];le=data['ell']
                h=rr*np.sin(t)+z*np.cos(t);fr=rr*np.cos(t)-z*np.sin(t);P=data['P'];v=data['P_rho']
                data.update(f=(rr*rr+z*z)/2,f_rho=fr,f_rhorho=1-h*n,f_uu=P[:,None]**2*(1-h*le)-P[:,None]*v[:,None]*fr)
                fn=out/('two-closed-meridians-on-the-repaired-radius-%d-%d.npz'%(i,rays));np.savez_compressed(fn,**data)
                rd['object']=m.paid.info(fn);rd['actual_stations']=len(ss);item['held'].append(rd)
            item['passed_both_layouts']=len(item['held'])==len(op['held']) and all('max_quarter' in rr and max(rr['max_quarter'])<0 and
                max(rr['shape_peaks'])<=B+3e-8 and max(rr['all_endpoint_errors'])<3e-6 for rr in item['held'])
            emit('TWO_MOMENT_REAL_MERIDIANS',dict(index=i,**item));save()
        report['status']='complete';report['number_held_passed']=sum(rec['passed_both_layouts'] for rec in report['held']);save()
    except BaseException as e:
        report.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('TWO_MOMENT_SHAPE_FINAL',dict(status=report['status'],inner_ns=report['inner_ns'],passed=report.get('number_held_passed'),error=report.get('error')))
if __name__=='__main__':main()
