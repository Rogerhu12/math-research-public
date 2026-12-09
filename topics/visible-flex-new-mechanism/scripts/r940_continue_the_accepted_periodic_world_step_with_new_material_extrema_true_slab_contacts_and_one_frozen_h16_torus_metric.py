"""Continue actual periodic control steps against one fixed comparison metric with exchanged material extrema and stored true focal coordinates."""
import io,json,hashlib,zipfile
from pathlib import Path
import numpy as np
from flint import arb,ctx
from large_periodic_world_loads import Projector,Values,ND
from full_spline_active_program import temporal_support,signed,solve
from full_periodic_world_driver import ticks
from selected_embedded_reference import load_world,material,bank,costs,old_reference
from registered_torus_changed_physical_proof import accepted
from after_positive_chart_physics import hot_sites
from off_knot_physical_rows import preserved
from affine_conformal_rows import mix,Basis,points,SH,DEN,Periods
from real_quadratic_world_trial import sample_H,period_record,val
from spatial_quadratic_world import class_directions
from next_anisotropic_torus import price
from embedded_affine_candidate import eigs
from constant_area_parallel_repair import report

def unique_rows(q):
    _,i=np.unique(np.rint(q*2**31).astype(np.int64),axis=0,return_index=True)
    return q[np.sort(i)]

def exchange(K,ts,g,fullq,T,area,train):
    G=bank(K,ts,g,fullq,area,train);lo,hi=eigs(G,T);res=np.stack((1-lo,hi-1),axis=-1)
    ids=set();peak=[]
    for i,v in enumerate(res):
        for k in (0,1):ids.update(np.argsort(-v[:,k])[:6].tolist())
        peak.append(v.max(axis=0))
    peak=np.array(peak);qt=unique_rows(np.vstack((points((35,41),.173),fullq[sorted(ids)])))
    actual_times=train[np.unique(np.r_[np.argsort(-peak[:,0])[:10],np.argsort(-peak[:,1])[:10]])]
    return qt,actual_times

def main():
    ctx.prec=188;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    _,ts,g,oldtimes=load_world();K,ts,_,initial_proof,branch=accepted()
    if branch!='integrable_periodic_spatial_controls':raise ArithmeticError('wrong physical world')
    g['material_map']=lambda q,t:material(q,t,g);g['proof']=initial_proof
    with zipfile.ZipFile(Path('..')/'saved.zip') as src:
        memb={Path(n).name:n for n in src.namelist()}
        identity=json.loads(src.read(memb['directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json']))
    for j,digest in identity['physical_hashes'].items():
        if hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=digest:raise ArithmeticError('registered physical world identity')
    spots=hot_sites(K,ts,g)
    qwide=unique_rows(np.vstack((g['q'],points((51,59),.827),points((31,37),.411))))
    A=Basis(points((101,111),.281),*SH,1);g['BA']=A
    Hwide=old_reference(g,qwide);gw=dict(g,q=qwide,Hinv=np.linalg.inv(np.linalg.cholesky(Hwide)))
    raw=unique_rows(np.vstack((g['BG'].x,spots[:,1:],points((49,57),.318))))
    g['BG']=Basis(raw,*SH,2);gw['BG']=Basis(unique_rows(np.vstack((raw,points((55,63),.647)))),*SH,2)
    training=np.unique(np.r_[ts[::4],ts[[0,1,2,3,139,140,168,-1]],(np.arange(37)+.691)/37])
    checked=np.unique(np.r_[ts,oldtimes,training,(np.arange(77)+.441)/77])
    gt=np.unique(np.r_[ts[::3],training,spots[:,0],(np.arange(41)+.317)/41]);hg=(37,43);B=Basis(points(hg),*SH,1)
    ht=np.unique(np.r_[training,ts[::3],0,ts[140],1]);prj=Projector()
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    moments=[];result={};history=[];proof=initial_proof
    for it in range(2):
        D=float(arb(proof['initial_physical_diameter']).upper())
        g['D']=gw['D']=D;g['proof']=proof
        q,tpeaks=exchange(K,ts,g,qwide,Hwide,A,training)
        g['q']=q;g['Hinv']=np.linalg.inv(np.linalg.cholesky(old_reference(g,q)))
        nodes=np.unique(np.r_[ts[::10],ts[[0,1,2,3,139,140,141,168,-1]],ts[[np.argmin(abs(ts-z)) for z in tpeaks]]])
        ac=np.unique(np.r_[nodes,tpeaks,spots[::max(1,len(spots)//35),0],(np.arange(21)+.447)/21]);hv=sample_H(K,ts,ac,g['BH'],g['hgrid'])
        T=g['BH'].jets(mix(g['f']['time'],float(g['frozen']['section']),g['source'])/DEN)[:,1:3]
        vs=class_directions(hv,Periods(T.reshape(*g['hgrid'],2,3)).H)
        rows=[];ends=[]
        for t in ac:
            st=Values(mix(ts,t,K),t,g,prj);m,dm,_=st.spectral();rr,dr,_,_=st.geometric();h,dh=st.periods(vs)
            if t==0:v,d,_=st.diam()
            else:v=np.zeros(1);d=np.zeros((1,ND))
            rows.append((temporal_support(ts,t,nodes),(m,rr,v,h),(dm,dr,d,dh)))
            if t in (0,1):ends.append(st)
        dx,sol=solve(rows,signed(ends,prj),len(nodes),.004 if it==0 else .003)
        result['nodes_'+str(it)]=nodes;result['direction_'+str(it)]=dx
        va=costs(bank(K,ts,g,qwide,A,checked),Hwide);gp,_=price(K,ts,gt,gw,());gp0=gp[:,2:4].max()
        HH=period_record(sample_H(K,ts,ht,B,hg),ht,ts);bk=price(K,ts,ac,g,())[0]
        trials=[];ranking=[]
        for gain in (1.,.5,.25,.125,.0625):
            c=ticks(ts,nodes,dx,gain);Y=prj.world(K,c);pr,_=price(Y,ts,ac,g,())
            h=period_record(sample_H(Y,ts,ht,B,hg),ht,ts);v=val(pr,h,pr[0,4]/bk[0,4])
            j=len(trials);trials.append(dict(gain=gain,work=v,period=h));ranking.append((v[0]+1.1*v[2]+.6*v[3]+100*max(0.,v[1]-.99955),j))
        take=None
        for _,j in sorted(ranking):
            rec=trials[j];v=rec['work']
            if v[2]>=HH[0] or v[3]>=HH[1] or v[1]>max(1.005,gp0):continue
            c=ticks(ts,nodes,dx,rec['gain']);Y=prj.world(K,c);z=costs(bank(Y,ts,g,qwide,A,checked),Hwide)
            if z.max()>=va.max()-1e-6:
                rec['wide_spectrum']=float(z.max());continue
            ep=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
            md=float(arb(ep['initial_physical_diameter']).upper());sg=[float(arb(a['lower']).lower()) for a in ep['signed']]
            gr=price(Y,ts,gt,gw,())[0];geo=float(gr[:,2:4].max()*md/D)
            rec.update(wide_spectrum=float(z.max()),wide_geometry=geo,diameter=md,signed=sg,image=ep['image_motion'])
            if geo<1 and min(sg)>.3 and arb(ep['image_motion'])>0:
                take=j;result['accepted_ticks_'+str(it)]=c;result['registered_spectrum_'+str(it)]=z;result['geometry_'+str(it)]=gr
                K=Y;proof=ep;break
        step=dict(selected=take,work_material=len(q),wide_material=len(qwide),active_times=len(ac),wide_times=len(checked),geometry_times=len(gt),parent_spectrum=float(va.max()),
            parent_geometry=float(gp0),parent_harmonic=HH,solver=sol,trials=trials)
        history.append(step);print('continued full registered periodic physical step',it,step,flush=True)
        if take is None:break
    result.update(material=qwide,held=checked,geometry_times=gt,period_times=ht,raw_hotspots=spots)
    np.savez_compressed(o/'successive_integrable_periodic_worlds_after_registered_spatial_exchange.npz',**result)
    report(o,'actual_successive_registered_world_steps_from_the_429_control_integrable_torus_parent.json',
           dict(history=history,physical_endpoint_proof=proof,comparison='same original h16 throughout'))
if __name__=='__main__':main()
