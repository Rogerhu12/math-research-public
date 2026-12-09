"""Identify the evaluated nonzero trial by its integer controls and recorded diameter tree."""
import hashlib
import json
from pathlib import Path
import numpy as np
from whole_24_physical_world_geometry import actual as parent_actual

def actual(read):
    f,root,parent,_=parent_actual(read)
    frame=read('period_obstruction_driven_true_cartesian_torus_world_and_its_registered_material_clock.npz')
    meta=json.loads((Path('previous')/'the_new_world_costs_with_measured_obstructing_class_energy_and_time_local_physical_gains.json').read_text())
    ids=np.flatnonzero(frame['tested_steps']==24)
    if len(ids)!=1:raise ArithmeticError('nonunique physical trial')
    i=int(ids[0]);gain=frame['gains'][i]
    if not np.all(gain==24) or meta['trials'][i]['step']!=24:raise ArithmeticError('different time gains')
    change=(gain[:,None,None,None]*frame['unit_control_update']+128)//256
    child=parent+change
    key=hashlib.sha256(child[0].astype('<i8').tobytes()).hexdigest()
    receipt=meta['actual_diameter_certificates'][key]
    cap=receipt['upper']
    if cap!=[42718646,16777216] or cap!=meta['trials'][i]['raw_D'] or not any(a[0]==cap[0] and a[-1]==0 for a in receipt['complete']):
        raise ArithmeticError('uncertified physical trial initial diameter')
    return f,root,parent,child,frame,i,cap
