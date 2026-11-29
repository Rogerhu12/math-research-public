"""Immutable dose-free ancestry and paid R925 whole-grid shape/transport operands."""
import json
from pathlib import Path

import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import (
    IDENT,basis,natural,radial_cells)
from r925_two_routes_through_the_whole_nonrigid_bridge import (
    GAUSS,actual_trials,anglegaps,cells_by_patch)


def tree_key(patch,t,phi):
    return sha(raw([IDENT,patch,aid(t),aid(phi)]))


class Reader:
    def __init__(self,book,labels,order,count,independent):
        self.book=book;self.labels=tuple(map(tuple,labels))
        self.order=order;self.count=count;self.independent=independent;self.data={}
        cells=radial_cells(IDENT,order,independent)
        p=anglegaps(count,independent);ph=p[:-1,None]+np.diff(p)[:,None]*GAUSS
        for patch,ids in cells_by_patch(cells):
            bounds=np.asarray([[cells[i][1],cells[i][2]] for i in ids])
            nodes=np.r_[bounds[0,0],bounds[:,1]]
            t=bounds[:,:1]+np.diff(bounds,axis=-1)*GAUSS
            self.prepare(patch,t[...,None],p[None,None,:])
            self.prepare(patch,nodes[:,None,None],ph[None,...])
            self.prepare(patch,nodes[:,None],p[None,:])

    def prepare(self,patch,t,phi):
        token=tree_key(patch,t,phi)
        if token in self.data:return
        key=[IDENT,patch,aid(t),aid(phi)]
        def original():
            field,shape=natural(IDENT,t,phi,patch)
            return six(field,shape)
        base=self.book.unit('R925_full_physical_source_six_at_exact_quadrature_labels',key,original)
        cols=[]
        if patch!='plate':
            for label in self.labels:
                # A linear Cartesian variation is stored once per physical mode and sample grid.
                block=self.book.unit('R925_clamped_cartesian_six_variation_without_material_substitution',
                                     [key,list(label)],lambda label=label:basis(label,t,phi,patch))
                cols.append(block)
        self.data[token]=(base,np.asarray(cols) if cols else None)

    def read_six(self,seed,labels,q,d,t,phi,patch):
        if seed!=IDENT:raise ValueError('different shared closed input')
        base,allcols=self.data[tree_key(patch,t,phi)]
        if not len(labels):return base,np.zeros_like(base)
        if tuple(map(tuple,labels))!=self.labels:raise ValueError('changed spatial mode order')
        if allcols is None:return base,np.zeros_like(base)
        def contract(v):
            nz=np.flatnonzero(v)
            if not len(nz):return np.zeros_like(base)
            if len(nz)==1:return v[nz[0]]*allcols[nz[0]]
            return np.einsum('k,k...->...',v[nz],allcols[nz],optimize=True)
        return base+contract(q),contract(d)

    def key(self,q):
        return [IDENT,list(map(list,self.labels)),aid(q),self.order,self.count,self.independent]

    def evaluation(self,q,d=None):
        key=self.key(q);derivative=d is not None
        if not derivative:d=np.zeros_like(q)
        def work():
            obs=actual_trials(self,IDENT,self.labels,q,d,self.order,self.count,self.independent)
            return collect(obs,derivative)
        if derivative:return self.book.unit('R925_full_differential_of_both_actual_paths_and_end_disk',
                                            [key,aid(d)],work)
        return self.book.unit('R925_complete_solved_killing_field_and_same_cap_cauchy_observation',key,work)


def collect(obs,direction):
    full=obs['direction' if direction else 'residual']
    cap=obs['cap_direction' if direction else 'cap']
    x=np.r_[full.ravel()/np.sqrt(full.size),cap.ravel()/np.sqrt(cap.size)]
    spatial=obs['spatial'];active=np.minimum(spatial,0.)
    # This signed C1 violation has value and derivative zero at an active equality.
    feat=active*active/(1-active)
    if direction:
        feat=obs['spatial_direction']*(active*(2-active))/(1-active)**2
        return np.r_[x,(feat/np.sqrt(feat.size)).ravel()]
    out=dict(rows=np.r_[x,(feat/np.sqrt(feat.size)).ravel()],
             radial=obs['radial'],angular=obs['angular'],coordinates=obs['coordinates'],
             raw_intervals=obs['raw_intervals'],angles=obs['angles'],
             spatial_min=spatial.reshape(-1,spatial.shape[-1]).min(axis=0),
             full_route_peak=float(np.max(abs(full))),disk_target_peak=float(np.max(abs(cap))),
             physical_debit=float(np.max(-active)),whole_continuous=False)
    ids=np.arange(spatial.size).reshape(spatial.shape)
    selected=[0,1,2,6,7,8,9,10,11]
    out['direct_rows']=np.r_[np.arange(x.size),x.size+ids[...,selected].ravel()]
    out['direct_geometry_debit']=float(np.max(np.maximum(-spatial[...,selected],0.)))
    out['rms_scaled']=float(np.linalg.norm(out['rows']))
    return out


def projection(labels,receipt,st):
    if (st['labels']!=receipt['original_labels'] or st['q']!=receipt['original_q'] or
        len(st['labels'])!=len(st['q'])):raise ValueError('original full 112 vector differs')
    old={tuple(l):float(q) for l,q in zip(st['labels'],st['q'],strict=True)}
    vals=[old.get(('field',i,j,k),0.) for _,i,j,k in labels]
    return np.asarray(vals,float)
