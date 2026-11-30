"""Evaluate the complete-insertion identity and keep all four original shell observations."""
from contextlib import contextmanager
from unittest.mock import patch
import numpy as np
from r851_native_paid_book import aid
from r884_two_full_shoulders_one_registered_position import material_gram
from r884_whole_changed_shell_and_all_mixed_observations import local_gram_qualifier
from r895_two_registered_worlds_and_all_shape_columns import phase_weight
from r917_positive_tilted_annulus_family_and_all_shoulder_controls import Target as SourceMetric
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import Target as FixedMetric,ID
import r917_whole_four_grid_and_positive_phase_observations as observer

ORIGINAL_FIELD=observer.field
ORIGINAL_SHELL=observer.full_shell
BODY='R910-S=1/8-h=1/16-drop=61/64-widen=.30'
CONFIG='R938-periodic-Darboux-complete-insertion-content-observers-v1'


def direct(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase):
    metric=joined.world.law;free=len(q)-10
    # The old body genuinely enters the b derivative, even at the endpoint.
    if b!=1. or free+1 in cols or type(metric) is not FixedMetric or type(metric.original) is not SourceMetric:
        return ORIGINAL_FIELD(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase)
    if any(i<0 or i>free for i in cols):raise ValueError('invalid registered direction')
    values=joined.split(q)[-1];w=phase_weight(phase)
    native=joined.meridians(t,p,a,values)['six']
    bounds=np.asarray([metric.point(book,v,None) for v in t])
    key=[CONFIG,ID,joined.port_id,aid(np.asarray(t)),aid(np.asarray(p)),float(phase),
         float(a),float(b),aid(values),aid(native),aid(bounds),list(cols)]
    def evaluate():
        ds=[]
        for i in cols:
            if i<338:ds.append(np.zeros_like(native))
            elif joined.two_phase and i==joined.endpoint_column:
                ds.append((1-w)*joined.meridians(t,p,a,values,'amplitude')['column'])
            else:
                par='amplitude' if i==free else i-338
                ds.append(joined.meridians(t,p,a,values,par)['column'])
        d=np.stack(ds,axis=-1) if ds else np.empty(native.shape+(0,))
        g,j=material_gram(native,d,bounds[:,0].mean(axis=1),bounds[:,1].mean(axis=1))
        return dict(body=native,direction=d,rows=g,columns=j,
                    qualifier=local_gram_qualifier(native,bounds[:,0],bounds[:,1]),source=bounds,
                    exact_full_insertion_uses_the_native_surface=True)
    return book.unit('R938_full_insert_native_six_and_actual_material_intervals',key,evaluate)


class PhysicalUnits:
    def __init__(self,book,t,phi,phase,order,tau,six_key,target_key):
        self.book=book;self.n_t=len(t);self.order=order;self.tau=tau
        self.full_grid=[aid(np.asarray(t)),aid(np.asarray(phi)),float(phase),six_key,target_key]
        self.mesh=None;self.bare=None

    def unit(self,kind,key,fn):
        if self.mesh is not None and kind in ('R910_full_angle_stationary_disks_and_shoulder_rings',
                                              'R910_all_stationary_partner_lower_bounds_at_moving_labels'):
            table=kind.endswith('moving_labels')
            start=int(key[-1]);size=128 if table else 384
            ix=self.bare[start:start+size];p,n=self.mesh[:2]
            conf=[256,6] if table else [self.n_t,self.order]
            # Both routines return local offsets into the exact ordered input vectors.
            same=[BODY,ID,self.full_grid,conf,float(self.tau),aid(p[ix]),aid(n[ix])]
            return self.book.unit('R938_content_'+kind,same,fn)
        v=self.book.unit(kind,key,fn)
        if kind=='R910_all_physical_patches_and_two_stationary_seams':
            self.mesh=v;self.bare=np.flatnonzero(v[3]<=1)
        return v


def whole_shell(book,source,t,phi,six,phase,order,tau,target_key):
    # full_shell itself includes the true t and phi, phase, rim order, tau, and aid(six) in its key.
    # The fixed targets refer to one actual R924 material and one fixed stationary body.
    six_key=aid(np.asarray(six))
    bridge_key=[CONFIG,ID,BODY,target_key]
    return ORIGINAL_SHELL(PhysicalUnits(book,t,phi,phase,order,tau,six_key,target_key),bridge_key,t,phi,six,phase,order,tau)


@contextmanager
def same_input_observers(receipts):
    tested=set();targets={}
    def checked(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase):
        free=len(q)-10;class_key=('columns' if cols else 'position')
        if b==1. and free+1 not in cols and class_key not in tested:
            # Compare the old implementation on genuine registered marks before accepting this algebraic branch.
            ts=np.asarray(t)[np.unique([0,len(t)//2,len(t)-1])];ps=np.asarray(p)[:min(3,len(p))]
            args=(book,model,joined,q,a,b,k,sc,ts,ps,cols,level,phase)
            previous=ORIGINAL_FIELD(*args);candidate=direct(*args)
            for name in ('body','direction','rows','columns','source'):
                l=np.asarray(previous[name]);r=np.asarray(candidate[name])
                if not np.isfinite(l).all() or not np.isfinite(r).all() or not np.array_equal(l,r):
                    raise ArithmeticError('direct complete-insertion comparison differs for '+name)
            lq=previous['qualifier'];rq=candidate['qualifier']
            if set(lq)!=set(rq) or any(not np.array_equal(lq[name],rq[name]) for name in lq):
                raise ArithmeticError('different Gram qualifier')
            receipts.append(dict(type=class_key,t=aid(ts),phi=aid(ps),columns=list(cols),
                                 true_material=aid(candidate['source']),six=aid(candidate['body'])))
            tested.add(class_key)
        data=direct(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase)
        target_id=aid(np.asarray(data['source']))
        k0=(aid(np.asarray(t))['sha256'],float(phase),aid(np.asarray(data['body']))['sha256'])
        if k0 in targets and targets[k0]!=target_id:raise ValueError('same physical label key belongs to different targets')
        targets[k0]=target_id
        return data
    def registered_shell(book,source,t,phi,six,phase,order,tau):
        key=(aid(np.asarray(t))['sha256'],float(phase),aid(np.asarray(six))['sha256'])
        if key not in targets:raise ArithmeticError('missing actual fixed material operands for physical geometry')
        return whole_shell(book,source,t,phi,six,phase,order,tau,targets[key])
    # The original complete and fixed_rows functions continue to issue all scheduled calls.
    with patch.object(observer,'field',checked),patch.object(observer,'full_shell',registered_shell):
        yield
