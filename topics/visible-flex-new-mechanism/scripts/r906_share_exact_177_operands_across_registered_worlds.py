"""Reuse original R906 operands only when the numerical operation has the same physical inputs."""
import argparse
from collections import Counter, defaultdict
import json
import time
from pathlib import Path
from unittest.mock import patch

import numpy as np
from completed_artifact_prefetch_20261128 import require
from r851_native_paid_book import plain, sha, rebuild, save_json
from r858_book_and_completed_donor import Paid, digest_file
from r893_exact_active_operands_on_the_new_closed_shell import ACTIVE
from r906_receive_all_9713_deeper_shell_units_and_original_checkpoint import (
    ADMIN, PARENT, FP, SOURCE, REQUEST_PIN, pin, read)


BASELINE = frozenset({
    'R895_certified_primitives_of_original_R877_law_and_all_paid_intersections',
    'R895_certified_fixed_R877_metric_at_actual_material_label',
    'R895_complete_R884_strip_at_shared_finite_material_rings',
})
STATIC = frozenset({'R906_exact_marked_planar_side_seam_six','R906_exact_all_stationary_partner_cells'})
BODY = 'R906-S=1/8-h=1/16-drop=61/64'
PHYSICAL = frozenset({
    'R906_all_physical_patches_and_two_stationary_seams','R906_ordered_same_phase_near_pairs',
    'R906_both_sampled_signed_normal_contacts','R906_full_angle_stationary_disks_and_shoulder_rings',
    'R906_all_stationary_partner_lower_bounds_at_moving_labels','R906_closed_shell_due_geometry_and_stationary_cell_witnesses',
    'R884_full_actual_PL_integer_diameter_block','R884_opposite_all_target_faces_from_one_source_hard_point',
    'R893_actual_full_incident_PL_integer_tree','R893_all_source_labels_and_attained_opposite_upper_hints',
    'R893_complete_directed_maximum_over_a_material_vertex_block','R893_source_vertices_against_the_entire_other_physical_mesh',
})
SCOPE_KEYS=('actual_r893','actual_r884','completed_r851_provider','completed_r858_artifact',
            'completed_r859_artifact','R859_original_scientific_bindings')
ORIGINAL_REQUEST=Path('topics/visible-flex-new-mechanism/computations/request-r906-registered-R895-active-worlds-and-new-equatorial-band-20261129.json')


def geometry_key(key):
    # In full_shell the source label precedes t, phi, phase, rim order, tau and the SHA of all six jets.
    # Retain every numerical argument. The static type tag also fixes the marks and all filling patches.
    if isinstance(key,list) and len(key)>=8 and key[0]==BODY:
        return [BODY,*key[2:]],True
    if isinstance(key,list):
        parts=[geometry_key(item) for item in key]
        return [a for a,_ in parts],any(b for _,b in parts)
    return key,False


class SourceCache:
    def __init__(self,root,same_static):
        self.root=root;self.same_static=same_static;self.in_setup=False
        self.report=read(ADMIN/'complete-177-provider.json')
        self.inventory=read(ADMIN/'all-original-paid-names-and-hashes.json')
        self.kind_counts=Counter();self.hit_counts=Counter();self.origins=set();self.logical=set()
        self.geom=defaultdict(list);self.signatures={};self.journal=root/'original-177-operand-reuse.jsonl'
        with (PARENT/'cost.jsonl').open('rb') as ledger:
            for raw in ledger:
                row=json.loads(raw)
                if row['event']!='saved':continue
                kind=row['kind'];self.kind_counts[kind]+=1
                if self.same_static and kind in PHYSICAL:
                    number,matched=geometry_key(row['key'])
                    if matched:
                        self.geom[plain([kind,number])].append((row['file'],row['key']))
        require(dict(self.kind_counts)==self.report['counts_by_kind'],'different original operation population')

    def signature(self,name):
        if name not in self.signatures:
            path=PARENT/'units'/name
            with np.load(path,allow_pickle=False) as dat:
                header=json.loads(dat['meta'].tobytes())
                payload=[]
                for k in sorted(set(dat.files)-{'meta'}):
                    array=dat[k];payload.append((k,array.dtype.str,list(array.shape),sha(array.tobytes())))
            self.signatures[name]=sha(plain([header['data'],payload]).encode())
        return self.signatures[name]

    def read_value(self,kind,key,original_key,name,reason):
        path=PARENT/'units'/name
        if name not in self.origins:
            require(digest_file(path)==self.inventory[name]['sha256'],'changed original scientific operand')
        with np.load(path,allow_pickle=False) as data:
            meta=json.loads(data['meta'].tobytes())
            require(meta['id']==FP and meta['kind']==kind and plain(meta['key'])==plain(original_key),
                    'different native identity, operator or parameters')
            answer=rebuild(meta['data'],data)
        logical=sha(plain([kind,key]).encode())
        if logical not in self.logical:
            with self.journal.open('a') as fp:
                fp.write(plain(dict(kind=kind,new_key=key,original_key=original_key,member=name,
                                    pin=self.inventory[name],proof=reason))+'\n')
            self.logical.add(logical);self.hit_counts[kind]+=1
        self.origins.add(name)
        return answer

    def fetch(self,kind,key):
        name=kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'
        if self.in_setup or kind in ACTIVE or kind in BASELINE or (self.same_static and kind in STATIC):
            if name in self.inventory:
                why=('unchanged original setup and opaque inputs' if self.in_setup else
                     'verified identical stationary body and all arguments' if kind in STATIC else
                     'unchanged ancestor field or primitive on identical arguments')
                return True,self.read_value(kind,key,key,name,why)
        if self.same_static and kind in PHYSICAL:
            number,matched=geometry_key(key)
            options=self.geom.get(plain([kind,number]),[]) if matched else []
            if options:
                selected=next(((n,k) for n,k in options if n==name),None)
                if selected is None:
                    if len(options)>1:
                        require(len({self.signature(n) for n,_ in options})==1,
                                'conflicting original values under identical numerical operands')
                    selected=options[0]
                n,k=selected
                return True,self.read_value(kind,key,k,n,'same body, six-jet SHA, grids, order, phase, radius and block')
        return False,None

    def write_report(self):
        save_json(self.root/'original-177-exact-reuse-account.json',dict(
            source=SOURCE,identity=FP,original_counts_by_kind=dict(self.kind_counts),
            actually_read_by_kind=dict(self.hit_counts),distinct_original_operands=len(self.origins),
            unique_current_coordinates=len(self.logical),same_stationary_body=self.same_static,
            first_checkpoint_was_not_a_completed_nonlinear_solution=True))


def launch(module,target,root,marker):
    p=argparse.ArgumentParser()
    p.add_argument('--request-path',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    args=p.parse_args();req=read(args.request_path);opt=read(args.config)
    require(pin(ORIGINAL_REQUEST.read_bytes())==REQUEST_PIN and
            digest_file(args.config)==req['source_sha256'][str(args.config)],'wrong material schedule')
    first=read(ORIGINAL_REQUEST);old_cfg=Path(first['common_parameters']['config'])
    require(digest_file(old_cfg)==first['source_sha256'][str(old_cfg)],'wrong original schedule')
    for k,v in read(old_cfg).items():
        # Only the later search loop consumes these amplitudes. Original setup receives no overrides.
        if k!='warm_right_strip_amplitude_insertion':
            require(k in opt and plain(v)==plain(opt[k]),'changed original setup input '+k)
    for k in SCOPE_KEYS:
        require(plain(first['scope'][k])==plain(req['scope'][k]),'changed upstream source '+k)
    require(req['scope']['active_metric_variant']==target,'different changed-material operation')
    same_static=req['scope']['stationary_body']==first['scope']['stationary_body']
    root=Path(root);root.mkdir(exist_ok=True)
    cache=SourceCache(root,same_static)
    native_setup=module.setup;native_unit=Paid.unit
    def setup(request,options,state,opening):
        cache.in_setup=True
        try:return native_setup(request,options,state,opening)
        finally:cache.in_setup=False
    def unit(book,kind,key,make):
        fresh_name=kind+'-'+sha(plain([book.id,kind,key]).encode())+'.npz'
        if fresh_name in book.saved:return native_unit(book,kind,key,make)
        start=time.monotonic()
        try:hit,answer=cache.fetch(kind,json.loads(plain(key)))
        finally:
            spent=time.monotonic()-start;book.io+=spent
            if book.stack:book.stack[-1][0]+=spent
        if hit:return answer
        return native_unit(book,kind,key,make)
    try:
        with patch.object(module,'setup',setup),patch.object(Paid,'unit',unit):
            out=module.run(req,opt,root)
    finally:cache.write_report()
    save_json(root/'final.json',out)
    print(marker+' '+plain(out),flush=True)
