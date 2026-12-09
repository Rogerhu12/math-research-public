"""Use the true three-slab focal addresses, both material motion signs and the marked harmonic class in successive anisotropic physical steps."""
import io
import zipfile
from pathlib import Path
import numpy as np
from flint import arb,ctx
from affine_conformal_rows import Sheet,cuts,propose,coordinates,compiled,reference,mapped,matrix,area_and_gradient
from next_anisotropic_torus import controls,net,price,Q
from geometry_of_half_anisotropic_step import actual_half
from end_fixed_conformal import receiver,Basis,points,SH,DEN,mix
from endpoint_conformal_proof import end_proof,world_nodes
from sharp_world_diameter_and_persistent_focal_points import centers
from actual_focal_samples import sample
from constant_area_parallel_repair import report

def new_sites(K,ts,origin):
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        paths={Path(name).name:name for name in z.namelist()}
        R=np.loadtxt(io.BytesIO(z.read(paths['remaining-full-step-focal.txt'])),dtype=np.int64,ndmin=2)
        g=np.load(io.BytesIO(z.read(paths['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz'])))
    if len(R)!=37861 or np.unique(R[:,0]).tolist()!=[0,1,2]:
        raise ValueError('unexpected source of continuous focal addresses')
    sites=[]
    for phase in [0,1,2]:
        work=R[R[:,0]==phase]
        yy=centers(np.column_stack((work,np.zeros((len(work),2),dtype=np.int64))))
        yy[:,0]=.5-np.sin(np.arcsin(1-2*yy[:,0])/3)
        values=np.concatenate([sample(K,ts,origin,phase,x,g['area'][phase],1.) for x in np.array_split(yy,int(np.ceil(len(yy)/512)))])
        selected=set()
        for j in np.argsort(-values):
            u,x,y=yy[j];cell=(int(4*u),int(2*SH[0]*x),int(2*SH[1]*y))
            if cell in selected:continue
            selected.add(cell);sites.append([ts[phase]+u*(ts[phase+1]-ts[phase]),x,y])
            if len(selected)>=32:break
    return np.array(sites)

def context(source,f,origin,marks,a,c,frozen,proof,spots):
    ix=int(a['shear_parent'])
    chart=dict(layers=marks['clock_layers'],nodes=marks['clock_nodes'],denominator=int(marks['denominator']))
    ba=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(source[0]/DEN,ba)
    q=points((49,55),.619)
    H=reference(source,f,float(frozen['section']),c['time'],c['chart'][ix]/int(c['chart_denominator']),q,
                frozen['layers']/int(frozen['denominator']),astar,ba)[0]
    raw=np.vstack([points((51,57),.771),marks['protected_focal_sites'],marks['objective_peak_coordinates'].reshape(-1,2),spots[:,1:]])
    _,ids=np.unique(np.rint((raw%1)*1.e8).astype(np.int64),axis=0,return_index=True)
    hg=(29,33)
    return dict(source=source,f=f,c=c,ix=ix,chart=chart,q=q,Hinv=np.linalg.inv(np.linalg.cholesky(H)),
                maps=origin,BA=ba,BG=Basis(raw[np.sort(ids)],*SH,2),BH=Basis(points(hg),*SH,1),
                hgrid=hg,fun=compiled(),D=float(arb(proof['initial_physical_diameter']).upper()),astar=astar)

def marked_points(K,st,k,g):
    layers=[z[k]/g['chart']['denominator'] for z in g['chart']['layers']]
    layers.append(g['c']['chart'][g['ix']][k]/int(g['c']['chart_denominator']))
    return world_nodes(K[k],points((25,29)),layers,g['f']['registered_shift'][k])

def marked_world(st,x,coef):
    A=matrix(coef)
    T=st.wa[:,1:3]@A.T;z=st.wa[:,0]@A.T;w,_=coordinates(st.b,z)
    scale=np.sqrt(st.g['astar']/np.mean(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)/w**2))
    y=x@A.T;d=(y*y).sum(1);w,_=coordinates(st.b,y)
    return scale*(y-d[:,None]*st.b)/w[:,None]

def signed_distance(x,y,weights,sign):
    w=np.asarray(weights);w=w/w.sum()
    a=x-w@x;b=y-w@y
    l,s,r=np.linalg.svd((a.T*w)@b)
    tr=s[0]+s[1]+sign*np.linalg.det(l@r)*s[2]
    return np.sqrt(max(0.,w@((a*a+b*b).sum(1))-2*tr))

def motion_rows(K,ends,g,proof):
    X=[marked_points(K,st,k,g) for k,st in zip((0,-1),ends)]
    zero=np.zeros(5);eps=2.e-6
    samples=[[marked_world(st,x,sign*eps*e) for e in np.eye(5) for sign in (-1,1)]
             for st,x in zip(ends,X)]
    x,y=[marked_world(st,v,zero) for st,v in zip(ends,X)]
    rows=[]
    for case,sg,th in zip(proof['signed'],(1,-1),(.311,.49)):
        ids=case['labels'];w=case['weights']
        def dist(v,z):return signed_distance(v[ids],z[ids],w,sg)/g['D']
        v=dist(x,y);a=np.asarray([dist(z,y) for z in samples[0]]).reshape(5,2)
        b=np.asarray([dist(x,z) for z in samples[1]]).reshape(5,2)
        rows.append((v,np.diff(a,axis=1).ravel()/(2*eps),np.diff(b,axis=1).ravel()/(2*eps),th))
    return rows

def score(P,H,ts,factor=1.):
    h=dict(H)
    return np.array([P[:,:2].max(),P[:,2:4].max()*factor,h[ts[140]]-h[0.],np.max(P[:,:2],axis=1).mean()])

def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n)
    K,ts,origin,proof=actual_half()
    f,source,_,_,_,_=receiver(read)
    marks=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    frozen=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    spots=new_sites(K,ts,origin);g=context(source,f,origin,marks,a,c,frozen,proof,spots)
    hot=origin['prices'];ot=origin['held'];crit=ot[np.unique(np.r_[np.argsort(-hot[:,2])[:9],np.argsort(-hot[:,3])[:9],np.argsort(-np.maximum(1-hot[:,0],hot[:,1]-1))[:9]])]
    def nearest(t):return np.unique([np.argmin(abs(ts-u)) for u in t])
    kk=nearest(np.r_[np.linspace(0,1,28),crit,ts[[0,1,2,3,4,24,139,140,141,150,-1]]])
    # Time knots are fixed before computing each direction; off-grid focal and
    # spectral peaks from an accepted state enter the next round explicitly.
    tests=np.unique(np.r_[ts[kk],spots[:,0],ts[::3],origin['knots'],origin['held'][::3],(np.arange(89)+.273)/89,1.])
    ht=ts[np.unique(np.r_[kk[::3],0,24,139,140,141,len(ts)-1])]
    tests=np.unique(np.r_[tests,ht])
    P,H=price(K,ts,tests,g,ht)
    histories=[];fields={'times':tests,'sites_from_true_pending_cells':spots,'energy_times':ht,'initial_prices':P,'initial_energy':H}
    for it,(trust,weight) in enumerate(((.009,.9),(.007,1.1),(.005,1.4))):
        base=score(P,H,ts);tn=ts[kk]
        ends=[Sheet(K[j]/DEN,ts[j],g) for j in (0,-1)]
        mm=motion_rows(K,ends,g,proof)
        sheets=[Sheet(K[j]/DEN,ts[j],g) for j in kk]
        rows=[cuts(st) for st in sheets]
        delta=propose(rows,tn,trust,motion=mm,period_weight=weight,geometric_margin=.9982)
        qualities=[]
        for step in (1.,.5,.25,.125,.0625,.03125):
            vals=[st.shape(step*d,True) for st,d in zip(sheets,delta)]
            Dfactor=np.max(vals[0][2])/np.max(rows[0][0][2])
            e=max(np.max(v[0]) for v in vals);geom=max(np.max(v[1]) for v in vals)*Dfactor
            hh=vals[list(kk).index(140)][3]-vals[0][3]
            merit=e+.9*hh+80*max(geom-.99925,0)
            qualities.append([step,merit,e,geom,hh])
        fields[f'delta_{it}']=delta;fields[f'knots_{it}']=tn
        trials=[];chosen=False
        for step,_,_,_,_ in sorted(qualities,key=lambda u:u[1]):
            coeff=controls(ts,tn,step*delta);Y=net(K,coeff)
            pr,he=price(Y,ts,tests,g,ht);est=score(pr,he,ts,pr[0,4]/P[0,4]);attempt=dict(gain=step,preliminary=est.tolist())
            trials.append(attempt)
            if est[0]>=base[0]-1e-6 or est[2]>=base[2]-1e-6 or est[1]>1.0015:continue
            fresh=end_proof(Y,source,f,c,g['ix'],g['chart'],origin['centers'][[0,-1]],marks['weights'])
            Dnew=float(arb(fresh['initial_physical_diameter']).upper())
            v=score(pr,he,ts,Dnew/g['D']);sg=[float(arb(z['lower']).lower()) for z in fresh['signed']]
            attempt.update(actual=v.tolist(),signed=sg,diameter=fresh['initial_physical_diameter'],image=fresh['image_motion'])
            if v[1]>=1 or min(sg)<=.3 or not arb(fresh['image_motion'])>0:continue
            fields[f'control_{it}']=coeff;fields[f'prices_{it}']=pr.copy();fields[f'energy_{it}']=he
            pr[:,2:4]*=Dnew/g['D'];g['D']=Dnew
            K=Y;P=pr;H=he;proof=fresh;chosen=True
            more=tests[np.unique(np.r_[np.argsort(-P[:,2])[:4],np.argsort(-P[:,3])[:4],np.argsort(-P[:,:2].max(1))[:6]])]
            kk=np.unique(np.r_[kk,nearest(more)])
            break
        histories.append(dict(baseline=base.tolist(),signed_working_rows=[a[0] for a in mm],provisional=qualities,
                              attempts=trials,accepted=chosen))
        print('true three-slab anisotropic joint step',it,base.tolist(),trials,chosen,flush=True)
        np.savez_compressed(o/'successive_real_anisotropic_period_and_motion_steps.npz',**fields)
        report(o,'three_slab_active_period_spectrum_and_directed_motion_exchange_on_the_actual_anisotropic_half_torus.json',
               dict(histories=histories,held_count=len(tests),remaining_address_locations=len(spots),endpoints=proof))
        if not chosen:break

if __name__=='__main__':main()
