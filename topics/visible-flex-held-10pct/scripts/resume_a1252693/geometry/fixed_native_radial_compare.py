"""Compare only independently accepted high physical annuli along the two fixed radial or angular coordinates."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from annulus_lobatto import restrict_or_lift


def sha(p):
    with p.open('rb') as file:return hashlib.file_digest(file,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def peak(z):return float(np.max(abs(z)))


def load(d,m,level,grid,records):
    fin=d/'final.json'
    if not fin.exists():
        hist=d/'original-radial/history.json';states=read(hist) if hist.exists() else []
        source=d/'original-radial/source.json'
        return None,dict(accepted=False,paid_original_steps=len(states),last_original=states[-1] if states else None,
                         input=sha(source) if source.is_file() else None)
    z=read(fin);assert z['accepted'] and z['theta_modes']==m and z['levels_radial']==level and z['original_node_mid_boundary_residual']<2e-9
    src=d/'original-radial/source.json';unit=d/'original-radial/unit-replay.json';assert z['refinement']['source_sha256']==sha(src) and z['refinement']['unit']==sha(unit)
    inp=read(src);urz=read(unit)
    assert inp['level']==level and inp['fixed_H_hex']==z['target_height_hex']==urz['initial_fixed_H'] and inp['fixed_cut']==z['fixed_actual_native_cut']
    assert z['unforced_original_physical_rows']==2*len(grid[level])*(2*m+1) and z['grid_words']==records['levels'][level]['sha256']
    assert z['metric']==records['metric'] and z['field_sha256']==sha(d/z['field']) and z['geometry_file_sha256']==records['geometry']
    with np.load(d/z['field']) as a:
        t=a['x'];y=a['y'].T;v=a['dy'].T;H=a['Hphysical'];s=a['slope'];ss=a['second']
    assert word(t)==word(grid[level])==z['grid_words'] and word(y)==urz['original_field_state'] and word(v)==urz['original_field_derivative']
    assert [float(h).hex() for h in H]==z['target_height_hex'] and z['positive_original_domain']>0
    return (t,y,v,H,s,ss,z),dict(accepted=True,original_residual=z['original_node_mid_boundary_residual'],D=z['positive_original_domain'],field=z['field_sha256'],source=sha(src))


def compare(kind,a,b):
    ta,ya,va,ha,sa,ssa,ra=a;tb,yb,vb,hb,sb,ssb,rb=b
    assert ra['metric']==rb['metric'] and ra['source_field_sha256']==rb['source_field_sha256']
    assert word(ha)==word(hb[:len(ha)]) and not np.any(hb[len(ha):])
    if kind=='radial':
        assert ra['theta_modes']==rb['theta_modes'] and ra['fixed_actual_native_cut']==rb['fixed_actual_native_cut']
        ix=np.searchsorted(tb,ta);assert word(tb[ix])==word(ta)
        interp=CubicHermiteSpline(ta,ya,va);ay=interp(tb);av=interp(tb,1);ay[ix]=ya;av[ix]=va
    else:
        assert word(ta)==word(tb) and ra['levels_radial']==rb['levels_radial']
        ay=restrict_or_lift(ya,rb['theta_modes']);av=restrict_or_lift(va,rb['theta_modes'])
    d=yb-ay;dv=vb-av;h=np.diff(tb)[:,None];m=rb['theta_modes'];f=2*np.arange(1,m+1)
    # Each old cubic is restricted to the common fine partition before forming
    # normalized Fourier sum bounds. The diagnostic uses binary64 interpolation.
    controls=[d[:-1],d[:-1]+h*dv[:-1]/3,d[1:]-h*dv[1:]/3,d[1:]]
    ders=[3*(r-l)/h for l,r in zip(controls[:-1],controls[1:],strict=True)]
    def magnitude(ctrl,offset,weights):
        return max(float(np.max(np.sum(abs(q[:,offset:offset+len(weights)])*weights,axis=1))) for q in ctrl)
    ps=np.zeros_like(sb);ps[:len(sa)]=sa;pps=np.zeros_like(ssb);pps[:len(ssa)]=ssa
    return dict(kind=kind,low=[ra['theta_modes'],ra['levels_radial'],ra['field_sha256']],high=[rb['theta_modes'],rb['levels_radial'],rb['field_sha256']],
        outer_physical_slope_max=peak(sb-ps),outer_physical_second_max=peak(ssb-pps),
        low_block_slope_max=peak(sb[:len(sa)]-sa),low_block_second_max=peak(ssb[:len(ssa)]-ssa),
        normalized_all_radius_u_theta_theta_coefficient_sum=magnitude(controls,0,f*f),
        normalized_all_radius_p_and_angular_derivative_coefficient_sum=magnitude(controls,m,np.r_[1.,f]),
        normalized_all_radius_u_x_angular_derivative_coefficient_sum=magnitude(ders,0,f),
        normalized_all_radius_p_x_coefficient_sum=magnitude(ders,m,np.ones(m+1)),
        max_normalized_inner_nonconstant_height_change=peak(d[0,:m]))


def main(a):
    registry=read(a.grid.with_suffix('.json'));assert sha(a.grid)==registry['npz']
    with np.load(a.grid) as p:grid={key:p[key] for key in ('level1','level2')}
    cases={};records={}
    for m in (40,48):
        for level in ('level1','level2'):
            key=f'm{m}-{level}'
            state,status=load(a.root/key/'radial-annulus',m,level,grid,registry)
            cases[m,level]=state;records[key]=status
    pairs=[]
    for label,left,right in [('radial',(40,'level1'),(40,'level2')),('radial',(48,'level1'),(48,'level2')),
             ('angular',(40,'level1'),(48,'level1')),('angular',(40,'level2'),(48,'level2'))]:
        if cases[left] is not None and cases[right] is not None:pairs.append(compare(label,cases[left],cases[right]))
    all_ok=all(v['accepted'] for v in records.values());a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),grid_receipt=sha(a.grid.with_suffix('.json')),
        all_four_unforced_accepted=all_ok,cases=records,paid_coordinate_comparisons=pairs),indent=2)+'\n')
    if not all_ok:raise ArithmeticError('The four independent unforced annuli have not all returned')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('root','grid','out'):p.add_argument('--'+n,type=Path,required=True)
    main(p.parse_args())
