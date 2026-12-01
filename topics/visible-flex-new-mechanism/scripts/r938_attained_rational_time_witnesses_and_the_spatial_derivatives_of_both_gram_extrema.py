"""Restore the actual two-clock input and exchange attained positive and negative Gram peaks with the free XYZ directions."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import hashlib
import json
import zipfile
import numpy as np
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import LIFT
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import (
    QUOTIENT, TAILS, xyz_weights, position)
from r938_physical_rows_for_material_time_clocks_and_moving_cartesian_helical_fields import as_columns
from r938_exact_gram_curvature_and_ordered_ball_time_polynomials_after_material_clock_registration import scalar_field,data
from r938_two_sided_whole_time_gram_extrema_of_a_marked_rational_helical_history import controls,extrema


def receive_clock(path,pin):
    with path.open('rb') as f:
        if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
            raise ValueError('different official two-clock archive')
    with zipfile.ZipFile(path) as z:
        names=[s for s in z.namelist() if Path(s).name=='state.json']
        if len(names)!=1:raise ValueError('one acquired two-clock state is required')
        state=json.loads(z.read(names[0]))
    a,b=(np.asarray(state[key],dtype=np.float64) for key in ('material_clocks','real_cartesian_changes'))
    dig=lambda x:hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()
    if (state['identity']!=pin['identity'] or dig(a)!=state['clock_sha256'] or dig(b)!=state['cartesian_sha256']
        or dig(a)!=pin['clock_q'] or dig(b)!=pin['cart_q'] or state['retained']!=pin['accepted']
        or state['trials']!=pin['trials'] or state['total_exclusive_ns']!=pin['exclusive_ns']
        or sum(state['cost_ns'].values())!=pin['exclusive_ns']):
        raise ValueError('inconsistent original controls, complete history or saved exclusive costs')
    if len(a)!=len(state['active_edges']) or len(b)!=len(a):
        raise ValueError('two-clock control edges and saved field do not agree')
    return state,a,b


def exact(a):
    return np.vectorize(lambda x:x if isinstance(x,Q) else Q(float(x)),otypes=[object])(a)


class MarkedField:
    def __init__(self,shell,edge,block,native):
        self.edge=edge;self.block=block;self.mesh=shell.mesh
        self.index={tuple(label):i for i,label in enumerate(self.mesh.labels)}
        self.shell=shell;self.native=native;self.base={};self.raw=None

    def data(self,label,clock,cart):
        key=tuple(label);i=self.index[key];block=self.block;e=self.edge
        if key not in self.base:
            if self.raw is None:self.raw=world(self.mesh,self.shell.nodes,self.shell.original,e)
            base=np.tensordot(LIFT,exact(self.raw[:,i]),axes=(1,0))
            base+=exact(self.shell.B[i])[None]@exact(self.native[7*e:7*e+8])
            self.base[key]=base
        base=self.base[key]
        adjusted=base+np.tensordot((TAILS.T*exact(clock[-3:]))@QUOTIENT,base,axes=(1,0))
        B=exact(block.spatial[i]);shape=np.stack([B@exact(z) for z in cart])
        if e!=len(self.shell.nodes)-2:shape[-1]*=0
        power=np.full((8,6,3),Q(0),dtype=object)
        for j in range(1,8):
            for k in range(j,8):
                power[k]+=(4 if j==7 else 1)*comb(7,j)*comb(7-j,k-j)*(-1)**(k-j)*shape[j-1]
        rate=scalar_field(block.b[i],clock[:-5])
        shift=np.asarray(rate,dtype=object)[:,None]*exact(block.boost)[None]
        power[1]+=shift;power[2]-=shift
        other=exact(block.rate[i]);dc=other/2;dc[0]-=Q(1,4)
        T=exact(self.mesh.f[i,1:3])
        return data(adjusted,rate,other+Q(float(clock[-4]))*dc,power,Q(float(clock[-5])),block.den_axis),T@T.T

    def times(self,label,clock,cart,tolerance,visits):
        six,g=self.data(label,clock,cart)
        return extrema(*controls(six,g),tolerance,visits)

    def physical_rows(self,label,t,clock,cart):
        block=self.block;e=self.edge;i=self.index[tuple(label)]
        weight=xyz_weights(t)
        if e!=len(self.shell.nodes)-2:weight[-1]=0.
        at=np.tensordot(weight,cart,axes=(0,0))
        v=position(block.grid[:,i:i+1],t,block.b[i:i+1],clock,block.rate[i:i+1],block.boost,
                   block.spatial[i:i+1],at,block.den_axis)[0]
        V=as_columns(*block.grid_columns(np.array([i]),t,clock,at))[0]
        frame=self.mesh.W[i]@v[1:3]
        val,U=np.linalg.eigh(frame@frame.T);rows=[]
        for j,kind,sg in ((0,3,-1.),(1,0,1.)):
            a=U[:,j]@self.mesh.W[i]
            grad=2*sg*(np.einsum('i,ikd->kd',a,V[1:3])@(a@v[1:3]))
            rows.append((kind,float(sg*(val[j]-1.)),e,grad[:len(clock)],
                         weight[:,None,None]*grad[len(clock):].reshape(1,-1,3)))
        return rows


def attained_witnesses(rows,makers,slot,clocks,cart,tolerance,visits,limit):
    output=[];times={e:set() for e in slot};targets=[]
    for j,bank in enumerate(makers):
        options=[]
        for e,mark in bank.items():
            local=[r for r in rows if r.get('grid')==j and r.get('edge')==e]
            if not local:continue
            top=max(local,key=lambda r:r['operator'])
            bottom=min(local,key=lambda r:r['minimum'][1])
            options.extend(((float(top['operator']),e,tuple(top['gram_peak'][0])),
                            (float(1.-bottom['minimum'][1]),e,tuple(bottom['minimum'][0]))))
        # Give the smaller eigenvalue one dedicated material label even if a severe expansion dominates.
        buckets=[options[::2],options[1::2]];picked=[]
        for k in range(limit):
            for bucket in buckets:
                ranked=sorted(bucket,key=lambda a:-a[0])
                if k<len(ranked) and ranked[k][1:] not in picked:picked.append(ranked[k][1:])
        for e,label in picked:
            mark=bank[e];ext=mark.times(label,clocks[slot[e]],cart[slot[e]],tolerance,visits)
            output.append(dict(grid=j,edge=e,label=list(label),extrema=ext))
            for r in ext:
                h=float(Q(r['actual_time']))
                times[e].add(h);targets.append((j,e,label,h))
    return output,times,targets
