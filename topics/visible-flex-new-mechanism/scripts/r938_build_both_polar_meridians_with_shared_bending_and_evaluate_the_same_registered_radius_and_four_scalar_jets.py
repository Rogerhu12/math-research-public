"""Measure new polar axes with an actual common bending interval and the radius recovered on the same disk."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_overlap_the_bending_of_two_closed_meridians_on_one_physical_interval_and_integrate_a_shared_metric as new
m=new.m
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);opt=cfg['overlap']
    t0=time.perf_counter_ns();doc=dict(status='entered',old_axis_speed_fits=0,old_free_clocks=0,new_central_cones=0,
        new_positive_speed_solutions=0,new_analytic_clocks=0,designs=[],actual=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;p=out/'summary.tmp';p.write_text(json.dumps(m.d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,z):print(tag,json.dumps(m.d.old.spatial.plain(z),allow_nan=False),flush=True)
    try:
        save();files={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in files.items():
            if m.paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Changed original physical geometry')
        with np.load(files['state']) as z:ruling=m.paid.NativeRuling.restore(z)
        with np.load(files['newclock']) as z:F=m.d.Disk(ruling,cfg['disk'],z)
        with np.load(files['native']) as z:cloud=z['X'][::32],z['N'][::32]
        E=np.eye(3)[:2];end=F.true(F.collar,np.array([0.,np.pi/2]));N=m.d.old.frame(end)[:,:,2];t=-m.prior.gates.unit(end[1,0])
        th=np.arctan2(-t[:,2],m.d.old.dot(t,E))%(2*np.pi);rr=m.d.old.dot(end[0,0],E);zz=end[0,0,:,2];ell=-m.d.old.dot(N,end[0,2])/F.pj**2
        degrees=np.arange(193)*(2*np.pi/193)
        fits=[]
        for H,B,frac in opt['physical_poses']:
            D=np.column_stack((rr,H-zz));cost=new.I(np.zeros(2),th)/B;g=D-cost
            low=max(th/B+np.linalg.norm(g,axis=1));high=min(th/B+np.sum(new.T(th/2)*g,axis=1)/np.cos(th/2))
            R=low+frac*(high-low);rows=[]
            for W in opt['band_widths']:
                iv=new.lens(R,F.pj,F.v,W)
                if iv is None:continue
                A,C,k=iv;pad=opt['edge_fraction']*W;a=A-pad;c=C+pad
                if a<.08 or c>R-.05 or k>B**2*.97:continue
                plans=[new.choose(tt,p,R,B,a,c,k,degrees) for tt,p in zip(th,D)];doc['new_central_cones']+=2
                if any('curvature' not in v for v in plans):continue
                gap=min(p['margin'] for p in plans);z=dict(H=H,B=B,R=R,total_length=R+F.collar,fraction=frac,
                    bandwidth=W,working_edges=[A,C],true_shared_interval=[a,c],core_K=k,required_rate=k/B,
                    real_turns=plans,minimum_support_margin=gap)
                rows.append(z);fits.append((gap,z))
            doc['designs'].append(rows);best=max(rows,key=lambda z:z['minimum_support_margin'],default=None)
            emit('SHARED_BEND_POSE',dict(H=H,B=B,R=R,examined=len(rows),best=best));save()
        ranked=sorted(fits,key=lambda z:z[0],reverse=True)
        # Choose distinct physical pose/width triples only. The four resulting moment equations
        # are computed on actual positive smooth densities, independently of the cone proposals.
        done=set();steps=0
        for gap,z in ranked:
            if gap<-1e-4 or steps>=opt['maximum_pairs']:break
            if z['H'] in done:continue
            H,B,R=z['H'],z['B'],z['R'];A,C=z['working_edges'];a,c=z['true_shared_interval'];k=z['core_K'];P=np.column_stack((rr,H-zz));plan=z['real_turns'];pcs=[];eps=[]
            if abs(plan[0]['curvature']-plan[1]['curvature'])<1e-5:continue
            spans=[th[i]-plan[i]['end_heading'] for i in range(2)];ratio=np.sqrt(spans[1]*ell[1]/(spans[0]*ell[0]))
            for i in range(2):
                axis=new.build(th[i],P[i],R,B,a,c,plan[i],1.4*(ratio if i else 1.),opt['polar_rates'][i],opt['speed_nodes'])
                doc['new_positive_speed_solutions']+=1
                if axis is None:break
                pcs.append(axis)
            if len(pcs)!=2:continue
            # Terminal speed ratio uses the exact relation between the ending curvatures;
            # its real square root is enclosed separately from the numerical construction.
            q=new.arc.exact
            exact_spans=[q(th[i])-q(pcs[i]['start'])-q(pcs[i]['rate'])*(q(c)-q(a)) for i in range(2)]
            br=new.boundary_ratio(exact_spans[1]*q(ell[1]),exact_spans[0]*q(ell[0]))
            term=[(q(1.4),q(1.4)),tuple(q(1.4)*r for r in br)]
            boxes=[]
            for j,axis in enumerate(pcs):
                proof=None
                for sub in (16,48,160):
                    proof=new.exact_axis(axis,term[j],sub)
                    if proof is not None:break
                boxes.append(proof)
            row=dict(design=z,exact_positive_moments=[v is not None for v in boxes],residuals=[p['residual'] for p in pcs],
                weight_intervals=[[[float(l),float(r)] for l,r in pp] if pp is not None else None for pp in boxes],held=[])
            doc['actual'].append(row);steps+=1;done.add(H)
            save1={}
            for j,axis in enumerate(pcs):
                save1.update({k+str(j):v for k,v in dict(nodes=axis['grid'],basis=axis['basis'],weights=axis['weights'],base=np.array(axis['base']),
                    speed=np.array(axis['b']),angle0=axis['start'],curvature=axis['rate'],angle1=axis['theta'],positions=axis['D']).items()})
                if boxes[j] is not None:
                    save1['proof'+str(j)]=np.array([[str(l),str(r)] for l,r in boxes[j]])
            fn=out/('shared-physical-curvature-and-two-complete-closed-meridians-%d.npz'%steps)
            np.savez_compressed(fn,**save1,R=R,H=H,B=B,ell=ell,Pj=F.pj,vj=F.v,A=a,C=c,lens_edges=[A,C],lens_K=k)
            row['actual']=m.paid.info(fn);emit('SHARED_TRUE_AXES',{key:v for key,v in row.items() if key!='held'});save()
            for grid in opt['physical_grids']:
                arr,outcome=new.moment_clock(pcs,R,F.pj,F.v,ell,H,A,C,k,grid);doc['new_analytic_clocks']+=1
                xs=[[0,0,H]];ns=[[0,0,1]];s=arr['s']
                # Exclude the repeated pole, retain every attained point and append the same hard native rim.
                for i in range(2):
                    th1=arr['theta'][1:,i];rad,drop=arr['position'][1:,i].T
                    for sg in (-1,1):
                        er=E[i]*sg;xs.extend(rad[:,None]*er+(H-drop[:,None])*[0,0,1])
                        ns.extend(np.sin(th1[:,None])*er+np.cos(th1[:,None])*[0,0,1])
                X=np.vstack((xs,cloud[0]));N=np.vstack((ns,cloud[1]));refl=np.array([1.,1.,-1.])
                outcome.update(grid=grid,actual_balls=m.d.old.spatial.balls(np.vstack((X,X*refl)),np.vstack((N,N*refl)),H/5,24))
                name=out/('complete-shared-polar-radius-and-true-four-frame-%d-%d.npz'%(steps,grid))
                rad,drop=arr['position'][:,:,0],arr['position'][:,:,1];height=H-drop-F.O[2];theta=arr['theta']
                support=rad*np.sin(theta)+height*np.cos(theta);fr=rad*np.cos(theta)-height*np.sin(theta)
                np.savez_compressed(name,**arr,definition=fn.name,f=(rad**2+height**2)/2,f_rho=fr,f_rhorho=1-support*arr['n'],
                    f_uu=arr['P'][:,None]**2*(1-support*arr['ell'])-arr['P'][:,None]*arr['P_rho'][:,None]*fr)
                outcome['object']=m.paid.info(name);row['held'].append(outcome);emit('SHARED_BEND_METRIC',outcome);save()
        doc.update(status='complete',scope='The support search proposes actual positions with a shared physical curvature interval. A positive four-column interval certificate closes the continuum speed masses to the finite native data, including both interval junctions. The moment clock is a numerical evaluation of a positive regularized acceleration with two interior moment corrections. Independent full radial integrations, sampled shape and registered quarter frames determine its scope. Failure of this limited shared-interval family does not exclude other bending controls.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('SHARED_BEND_FINAL',{k:doc[k] for k in ('status','inner_ns','new_central_cones','new_positive_speed_solutions','new_analytic_clocks','error') if k in doc})
if __name__=='__main__':main()
