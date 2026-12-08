"""Read saved potentials on the registered physical annuli and measure their full levelwise speed envelopes."""
import json
import sys
from pathlib import Path

import numpy as np


def speed(V, F, u):
    out = np.empty(len(F))
    for begin in range(0, len(F), 65536):
        ids = F[begin:begin+65536]
        X = V[ids]
        a = X[:,1]-X[:,0]
        b = X[:,2]-X[:,0]
        cross = np.cross(a,b)
        twice_area_sq = np.sum(cross*cross,axis=1)
        if np.min(twice_area_sq) <= 0:
            raise ArithmeticError('degenerate physical triangle')
        du = u[ids[:,1:]]-u[ids[:,0],None]
        cov = du[:,0,None]*np.cross(b,cross)+du[:,1,None]*np.cross(cross,a)
        out[begin:begin+len(ids)] = np.linalg.norm(cov,axis=1)/twice_area_sq
    return out


def level_envelopes(lo,hi,speeds,count):
    # Store extrema on a dyadic decomposition of each leaf interval [lo,hi).
    m = 1 << (int(count)-1).bit_length()
    low = np.full(2*m,np.inf)
    high = np.full(2*m,-np.inf)
    good = hi>lo
    L,H,T = lo[good].copy()+m,hi[good].copy()+m,speeds[good]
    if np.any(T<=0) or not np.isfinite(T).all():
        raise ArithmeticError('nonpositive speed on an open potential interval')
    while len(L):
        odd = (L%2)==1
        np.minimum.at(low,L[odd],T[odd])
        np.maximum.at(high,L[odd],T[odd])
        L += odd
        odd = (H%2)==1
        H -= odd
        np.minimum.at(low,H[odd],T[odd])
        np.maximum.at(high,H[odd],T[odd])
        L //= 2
        H //= 2
        active = L<H
        L,H,T = L[active],H[active],T[active]
    n = 1
    while n<m:
        sl=slice(2*n,4*n)
        low[sl]=np.minimum(low[sl],np.repeat(low[n:2*n],2))
        high[sl]=np.maximum(high[sl],np.repeat(high[n:2*n],2))
        n *= 2
    return low[m:m+count],high[m:m+count]


def directed_pair(j,lo,hi,values,V,F,u,lev):
    active = np.flatnonzero((lo<=j)&(hi>j))
    ids = active[[np.argmin(values[active]),np.argmax(values[active])]]
    bottom = max(np.min(u[F[k]]) for k in ids)
    top = min(np.max(u[F[k]]) for k in ids)
    if not (bottom<top and bottom<=lev[j] and top>=lev[j+1]):
        raise ArithmeticError('need real overlap of two open face intervals')
    return dict(level_index=int(j),level_bounds=lev[j:j+2].tolist(),
                common_face_potential_window=[float(bottom),float(top)],
                slow_and_fast_face_ids=ids.tolist(),raw_material_vertex_ids=F[ids].tolist(),
                actual_world_positions=V[F[ids]].tolist(),nodal_potentials=u[F[ids]].tolist(),
                min_max_speed=values[ids].tolist(),
                triangle_edge_lengths=np.linalg.norm(np.roll(V[F[ids]],1,axis=1)-V[F[ids]],axis=2).tolist())


def price(z,label):
    V,F,u = z['V'],z['F'],z['u']
    lev,left,right = z['levels'],z['left'],z['right']
    dt=np.diff(lev)
    pos=lev[:-1]>=0
    AC=dt*(2*left[:,1]*left[:,2]+left[:,1]*right[:,2]+right[:,1]*left[:,2]+2*right[:,1]*right[:,2])/6
    BB=dt*(left[:,0]**2+left[:,0]*right[:,0]+right[:,0]**2)/3
    W=float(AC[pos].sum())
    I=float((AC[pos]-BB[pos]).sum())
    expected=float(z['I'])
    if abs(I-expected)>2e-10*max(1.,abs(I)) or not 0<I<W:
        raise ArithmeticError(('coarea registration', label, I, expected,W))
    E=I/W
    true_levels,ix=np.unique(u,return_inverse=True)
    if not np.array_equal(true_levels,lev):
        raise ArithmeticError('stored level cuts do not index these material vertices')
    lo=np.min(ix[F],axis=1)
    hi=np.max(ix[F],axis=1)
    h=speed(V,F,u)
    mn,mx=level_envelopes(lo,hi,h,len(dt))
    if not(np.isfinite(mn[pos]).all() and np.isfinite(mx[pos]).all()):
        raise ArithmeticError('open level without a physical triangle')
    delta=np.log(mx/mn)
    targets=np.flatnonzero(pos)
    peak=int(targets[np.argmax(delta[pos])])
    # Filter by positive level width only in the secondary diagnostics, never in the primary maximum.
    widths=np.array([0.,1.e-10,1.e-7,1.e-5,1.e-4])
    threshold=[]
    for w in widths:
        ids=np.flatnonzero(pos&(dt>w))
        if len(ids):
            jj=int(ids[np.argmax(delta[ids])])
            threshold.append(dict(minimum_level_width=float(w),retained_intervals=len(ids),
                                  max_log=float(delta[jj]),max_relative=float(np.tanh(delta[jj])),level_index=jj))
    selected=directed_pair(peak,lo,hi,h,V,F,u,lev)
    largest=float(delta[peak])
    expected_bound=float(2*np.arctanh(np.sqrt(E)))
    if largest+2e-9<expected_bound:
        raise ArithmeticError('integrated lower bound inconsistent with intersecting faces')
    out=dict(label=label,physical_vertices=len(V),physical_faces=len(F),level_intervals=len(dt),
             half_two_ended_trace=float(z['T']),coarea_I=I,integrated_flux_times_inverse_speed=W,
             normalized_coarea_defect=E,lower_max_log=expected_bound,lower_max_relative=2*np.sqrt(E)/(1+E),
             actual_level_max_log=largest,actual_level_max_relative=float(np.tanh(largest)),
             narrow_interval_diagnostics=threshold,worst_overlapping_pair=selected)
    return out,dict(levels=lev,open_interval_min_speed=mn,open_interval_max_speed=mx,
                    flux_times_inverse_speed_integral=AC,actual_length_squared_integral=BB)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for item in cfg['registrations']:
        path=root/str(item['artifact_id'])
        found=list(path.rglob(item['member']))
        if len(found)!=1:raise FileNotFoundError((str(path),item['member'],found))
        with np.load(found[0]) as z:rep,arrays=price(z,item['label'])
        print('EXACT_REGISTERED_LEVEL_COAREA_BOUND_AND_ALL_OPEN_TRIANGLE_PAIR_CONTRAST',json.dumps(rep),flush=True)
        (out/(item['label']+'.json')).write_text(json.dumps(rep,indent=2)+'\n')
        np.savez_compressed(out/(item['label']+'-all-open-levels.npz'),**arrays)


if __name__=='__main__':
    main()
