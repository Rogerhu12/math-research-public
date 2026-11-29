"""Actual retained R851/R855 six-jet rows versus the newly certified material six-jets."""
from fractions import Fraction as Q
from pathlib import Path
import json
import time
import numpy as np
from r851_native_paid_book import aid,rebuild
from r857_complete_finite_shoulder_position_bounds import R,rng,rational
from r858_book_and_completed_donor import digest_file
from r858_continuous_ordered_normal_ball_blocks import bounds,hull
from r858_full_depth_trial_jets import PI,lit,sine_cosine
from r858_frozen_metric_and_all_material_jets import gram_circle,metric_range,one_metric


def source_tables(root,opt,q,book):
    prefix='units/marked_world_six_and_all_actual_gram-'
    for name,pin in opt['members'].items():
        if not name.startswith(prefix):continue
        stamp=time.monotonic()
        path=(root/name).resolve()
        if root.resolve() not in path.parents or path.stat().st_size!=pin['bytes'] or digest_file(path)!=pin['sha256']:
            raise ValueError('missing completed physical operand '+name)
        with np.load(path,allow_pickle=False) as data:
            m=json.loads(bytes(data['meta']).decode())
            if m['kind']!='marked_world_six_and_all_actual_gram' or m['id']!=opt['parent_identity']:
                raise ValueError('foreign marked six-jet table')
            if m['key'][1]!=aid(q):continue
            refs=m['data']
            z={k:rebuild(refs[k],data) for k in ('raw_world','six','sigma','m','design_radius','residual','witness','peak')}
            z['target_tables']={'t':rebuild(refs['target_tables']['t'],data)}
        book.io+=time.monotonic()-stamp
        yield name,m['key'][0][2],z


def angular_operand(sigma):
    x=lit(sigma)
    if x==0:return Q(0),Q(0)
    q=int((2*x/((PI[0]+PI[1])/2))//1)
    if q<0 or not q*PI[1]/2<=x<=(q+1)*PI[0]/2:
        raise ValueError('ambiguous original raw azimuth quadrant')
    # Enclose the exact half-quadrant before using sin/(1+cos).
    from r858_continuous_ordered_normal_ball_blocks import interval
    delta=rational(x)-interval(PI[0]*q/2,PI[1]*q/2)
    sn,cs=sine_cosine(delta)
    u=sn/(1+cs)
    return Q(q)+max(Q(0),lit(u.lo)),Q(q)+min(Q(1),lit(u.hi))


def delta_row(atlas,coef,native,index,angular):
    t=lit(native['target_tables']['t'][index])
    raw=np.asarray(native['raw_world'])[:,index];old=np.asarray(native['six'])[:,index]
    sig=np.asarray(native['sigma'][index]);n=len(sig)
    if raw.shape!=(7,n,3) or old.shape!=(6,n,3):raise ValueError('different native six-jet layout')
    marked=gram_circle(atlas,coef,t,t,angular)
    results=[];raw_changes=[]
    for j,s in enumerate(sig):
        l,r=angular_operand(s)
        box=atlas.box(t,t,l,r)
        raw_changes.append([[bounds(box[i][k]-rng(float(raw[k,j,i]))) for i in range(3)] for k in range(7)])
        if not marked['complete']:continue
        phi=float(2*np.pi*j/n)
        selected=[row for row,mark in zip(marked['material_six'],marked['angular_mark_six'],strict=True)
                  if mark[0][0]<=phi<=mark[0][1]]
        # The exact mathematical terminal of the angular material is 2*pi;
        # the original finite grid stores only half-open angles [0,2*pi).
        if not selected:raise ArithmeticError('angular accumulation omitted an actual target')
        changes=[]
        for k in range(6):
            line=[]
            for i in range(3):
                y=hull([R(*row[k][i]) for row in selected])
                line.append(bounds(y-rng(float(old[k,j,i]))))
            changes.append(line)
        results.append(changes)
    m,D=metric_range(atlas.w,coef,t,t)
    return dict(t=str(t),all_original_raw_jets_delta=raw_changes,all_original_marked_six_delta=results,
            original_material_angles=n,marked_enclosure_complete=marked['complete'],
            same_frozen_g_m_D_difference=[bounds(m-float(native['m'][index])),
                                         bounds(D-float(native['design_radius'][index]))],
            previous_mark_primitive_reused=False)


def shell_peak_source(root,opt,q,book):
    """The original shell grid has a Cartesian K mesh instead of a marked Gram table."""
    prefix='units/closed_mesh_and_both_normals-'
    names=[n for n in opt['members'] if n.startswith(prefix)]
    if len(names)!=1:raise ValueError('expected exactly one original terminal shell mesh')
    def get(name,fn):
        start=time.monotonic();pin=opt['members'][name];path=(root/name).resolve()
        if root.resolve() not in path.parents or path.stat().st_size!=pin['bytes'] or digest_file(path)!=pin['sha256']:
            raise ValueError('different original shell member '+name)
        with np.load(path,allow_pickle=False) as z:
            m=json.loads(bytes(z['meta']).decode())
            if m['id']!=opt['parent_identity']:raise ValueError('foreign shell mesh or coordinate')
            value=fn(m,z)
        book.io+=time.monotonic()-start
        return value
    def mesh(m,z):
        if m['kind']!='closed_mesh_and_both_normals' or m['key'][1]!=aid(q):
            raise ValueError('incorrect terminal shell key')
        packed=m['data']['@@']
        return m['key'][0],[rebuild(x,z) for x in packed[:4]]
    name=names[0];key,(P,N,K,L)=get(name,mesh)
    from r851_native_paid_book import plain,sha
    kind='literal_world_field_and_radial_basis'
    pos='units/'+kind+'-'+sha(plain([opt['parent_identity'],kind,key]).encode())+'.npz'
    def coordinate(m,z):
        if m['kind']!=kind or m['key']!=key or key[2]!='shell':
            raise ValueError('different original actual shell-grid coordinates')
        return tuple(rebuild(m['data'][k],z) for k in ('t','s'))
    t,s=get(pos,coordinate)
    def locate():
        j=int(np.argmax(K));label=int(L[j])
        data=dict(member=name,source_coordinates=pos,original_vertex=j,region=label,
                  peak=float(K[j]),world=P[j].tolist(),normal=N[j].tolist())
        if label==1:
            ix=np.flatnonzero(L==1)
            if len(ix)!=len(t)*len(s) or not np.all(np.diff(ix)==1):
                raise ValueError('original shell row ordering does not match actual grid')
            r,h=divmod(j-int(ix[0]),len(s))
            data.update(t=float(t[r]),sigma=float(s[h]),radial_row=int(r),angular_row=int(h))
        return data
    return book.unit('R858_locate_actual_original_shell_K_peak',[book.id,name,pos],locate)


def all_real_target_rows(world,coef,native):
    """Enclose the difference from the actual stored work/validation target at every retained radius."""
    rows=[]
    for i,tf in enumerate(native['target_tables']['t']):
        t=lit(tf);old=[float(native['m'][i]),float(native['design_radius'][i])]
        choices={}
        for mode in ('binary_source_lift','published_decimal'):
            current=one_metric(world,coef,t,t,mode)
            choices[mode]={'enclosures':[bounds(z) for z in current],
                          'minus_original_native':[bounds(z-v) for z,v in zip(current,old,strict=True)]}
        rows.append(dict(t=pair_ratio(t),original=old,explicit_targets=choices))
    return rows


def pair_ratio(q):
    return [str(q.numerator),str(q.denominator)]
