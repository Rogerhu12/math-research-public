"""Evaluate the same body from independently prescribed unit directions and a physical disk rim."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r940_invert_arbitrary_star_directions_on_the_fixed_initial_rolling_crown_and_evaluate_the_whole_nonuniform_material_cap as ray
import r940_integrate_both_full_initial_rolling_crown_layouts_and_verify_the_fixed_relative_smoothing_jets_and_open_cylindrical_collar as documented
g=ray.core
def save(out,name,**arrays):
    p=out/name
    np.savez_compressed(p,**arrays)
    return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def main(out):
    start=time.perf_counter()
    M=ray.RadialInitial(192);files=[];comparisons=[]
    ar=documented.true_area(M);target=ar.sum()-.30*M.cycle
    for k,(nr,na,offset) in enumerate([(24,112,.3721),(40,176,.815311)]):
        q,w=np.polynomial.legendre.leggauss(nr);t,wt=(1+q)/2,w/2
        beta=2*np.pi*(np.arange(na)+offset)/na
        b,t=np.meshgrid(beta,t,indexing='ij')
        weights=np.broadcast_to((2*np.pi/na)*wt,b.shape).ravel()
        z=M.cap_disk(b.ravel(),t.ravel(),parameter_weight=weights)
        assert np.all(z['weight']>0) and np.max(abs(z['requested_direction']-z['spherical_direction']))<2.e-10
        files.append(save(out,f'direction-prescribed-crown-whole-upper-cap-{k}.npz',parameter_weight=weights,**z))
        row=dict(rule=[nr,na,offset],area=float(z['weight'].sum()),raw_comparison=target,area_difference=float(z['weight'].sum()-target),
            counts=np.bincount(z['patch'],minlength=3).tolist(),min_support=z['support'].min())
        comparisons.append(row);print('DIRECTION_LAYOUT',json.dumps(row),flush=True)
    h=np.array([.129901,2.193322,4.45713,5.91386,7.14873,8.883,14.337,22.1285,29.1599])
    b=M.frame(h)[5];checks=[];raw_errors={}
    for tag,patch,x,y in [('wall-interior','wall',h,.51*b),('fillet-start','canal',h,h*0),('fillet-middle','canal',h,.53+h*0),
                         ('fillet-end','canal',h,1+h*0),('roof-pole','roof',np.array([g.C0[0]]),np.array([g.C0[2]]))]:
        X=M.raw(patch,x,y)[0];u=g.normalize(X-g.O);ref=M.chart(patch,x,y);got=M.directions(u)
        er={key:float(np.max(abs(ref[key]-got[key]))) for key in ['W','N','physical_W','physical_II','G']}
        # Hessians on an epsilon-wide smoothed seam have a separate foot-location sensitivity.
        pe=float(np.max(np.linalg.norm(got['W'][0]-ref['W'][0],axis=1)))
        assert pe<1.e-10 and er['N']<2.e-9
        raw_errors[tag]=dict(position=pe,components=er,returned_patch=got['patch'].tolist())
        files.append(save(out,'incoming-reference-'+tag+'.npz',reference_W=ref['W'],reference_N=ref['N'],reference_II=ref['physical_II'],**got))
        if tag in ('wall-interior','fillet-middle','roof-pole'):
            ids=np.flatnonzero(g.dot(got['N'],u)>.25);checks.extend(u[ids[:4]])
    # Incoming tangent and second derivatives in a fixed sphere chart from direct positions.
    u=np.array(checks);z=M.directions(u);f=z['spherical_frame'];W=z['W'];fd=[]
    for step in (3.e-4,1.e-4,3.e-5):
        def point(a,b):
            d=g.normalize(u+step*(a*f[:,0]+b*f[:,1]))
            return M.directions(d)['W'][0]
        xx=point(1,0);xm=point(-1,0);yy=point(0,1);ym=point(0,-1);p=W[0]
        t1=(xx-xm)/(2*step);t2=(yy-ym)/(2*step)
        a=(xx+xm-2*p)/step**2;c=(yy+ym-2*p)/step**2
        ac=(point(1,1)-point(-1,1)-point(1,-1)+point(-1,-1))/(4*step**2)
        V=np.stack((p,t1,t2,a,ac,c));er=np.linalg.norm(V-W,axis=-1)/(1+np.linalg.norm(W,axis=-1))
        fd.append(dict(step=step,errors=er.max(axis=1).tolist()))
        files.append(save(out,f'directional-two-jet-finite-differences-{len(fd)}.npz',fd_W=V,error=er,**z))
    if min(max(a['errors']) for a in fd)>3.e-5:raise ArithmeticError(('directional two-jet discrepancy',fd))
    beta=2*np.pi*(np.arange(319)+.12991)/319
    endpoint=M.cap_disk(beta,np.ones(len(beta)))
    hard=M.hard(endpoint['edge_material_l'],np.full(len(beta),.30))
    he=np.max(np.linalg.norm(hard[0]-endpoint['W'][0],axis=1))
    assert he<3.e-10 and np.all(endpoint['patch']==0)
    files.append(save(out,'direction-prescribed-disk-edge-and-literal-material-frame.npz',hard_W=hard,**endpoint))
    report=dict(area=ar.tolist(),cut_height=.30,target_raw=target,layouts=comparisons,hard_max_position_error=float(he),
                directional_source_charts=raw_errors,finite_differences=fd,files=files,seconds=time.perf_counter()-start,
                scope='Same fixed initial surface and epsilon. Incoming cap directions and angular quadratures.')
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('DIRECTION_INVERSE_RETURN',json.dumps(report),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
