"""Locate R862's two-sided discrepancies using the original retained field, rows and derivative.

This module accounts for new diagnostic operations. It never builds a coordinate column, a
spectrum, a mesh or a registered signed field. Both baseline grids and all six signed pairs
per original model come from the natural archive.
"""
from collections import OrderedDict
import io
import json
from types import SimpleNamespace
import numpy as np

from r851_native_paid_book import aid, plain, rebuild, sha
from r862_complete_physical_observer_and_true_tail import physical_rows
from r862_single_synchronized_world_tensor import at

COL='r862_one_complete_two_grid_actual_column'
FIELD='r862_actual_single_material_world_and_all_physical_jets'
OBS='r862_complete_true_material_gram_and_all_physical_readouts'
MESH='r862_two_actual_phase_closed_meshes_and_all_geometric_queries'
SYNC='r862_full_signed_root_and_one_C2_synchronization_correction'
DSYNC='r862_complete_direction_of_single_physical_synchronization'


class Native:
    def __init__(self,archive,provider,inventory):
        self.z=archive;self.prefix=provider['native_root'];self.identity=provider['identity']
        self.inventory=inventory;self.cache=OrderedDict();self.byte_reads=0

    def name(self,kind,key):
        return kind+'-'+sha(plain([self.identity,kind,key]).encode())+'.npz'

    def file(self,name):
        if name in self.cache:
            self.cache.move_to_end(name);return self.cache[name]
        member=self.prefix+'units/'+name;b=self.z.read(member)
        if sha(b)!=self.inventory[member]['sha256']:
            raise IOError('different original '+member)
        self.byte_reads+=len(b)
        with np.load(io.BytesIO(b),allow_pickle=False) as npz:
            meta=json.loads(npz['meta'].tobytes())
            if meta['id']!=self.identity or self.name(meta['kind'],meta['key'])!=name:
                raise ValueError('different semantic source '+name)
            value=rebuild(meta['data'],npz)
        if len(self.cache)>=16:self.cache.popitem(last=False)
        self.cache[name]=value
        return value

    def value(self,kind,key):
        return self.file(self.name(kind,key))


def norm(x):
    return float(np.linalg.norm(np.asarray(x,dtype=np.float64)))


def peak(x):
    a=np.asarray(x)
    if not a.size:return dict(index=None,absolute=0.,l2=0.)
    where=np.unravel_index(np.argmax(np.abs(a)),a.shape)
    return dict(index=[int(i) for i in where],absolute=float(np.abs(a[where])),l2=norm(a))


def ratio(a,b):
    return norm(a-b)/max(1.,norm(a),norm(b))


def blocks(r,na,selected,nrow):
    cells=r*na;start=0
    groups=[]
    for family,n in [('gram',3),('negative_signed_minor',3),('positive_signed_minor',3)]:
        for k in range(n):groups.append((family+str(k),slice(start+k,start+3*cells,3),True))
        start+=3*cells
    names=['diameter','hausdorff']+['ordered_normal_'+str(i) for i in range(len(selected['nodes']))]
    names+=['revolved_'+a['name'] for a in selected['revolved']]
    if start+len(names)!=nrow:raise ValueError('incorrect physical row inventory')
    return groups+[(s,slice(start+j,start+j+1),False) for j,s in enumerate(names)]


def clock_difference(plus,minus,base,model,h):
    if plus['branch']!=base['branch'] or minus['branch']!=base['branch']:
        raise ValueError('changing represented height root branch')
    a,b,d,ref=(v['coeff'] for v in (plus,minus,model,base))
    long=np.clongdouble
    sec=np.asarray((a.astype(long)-b.astype(long))/(2*np.longdouble(h)),dtype=complex)
    err=sec-d
    # The coefficients are rfft(samples)/N, N odd, by the original source.
    n=2*a.shape[2]-1
    angular=np.fft.irfft(err*n,n=n,axis=2)
    even=np.asarray((a.astype(long)+b.astype(long)-2*ref.astype(long))/2,dtype=complex)
    even_grid=np.fft.irfft(even*n,n=n,axis=2)
    tt=base['control_t']
    details=[]
    for i in range(3):
        p=peak(angular[i]);ii,j,k=p['index']
        details.append(dict(radial_order=i,directional_discrepancy=p,t=float(tt[ii]),angle=int(j),
            phi=float(2*np.pi*j/n),component=int(k),symmetric_midpoint_defect=peak(even_grid[i])))
    out=dict(control_nodes=n,control_count=len(tt),minimum_radial_cell=float(np.diff(tt).min()),
             branch=base['branch'],physical_three_orders=details)
    for k in ('height_nodes','finite_clock_r','finite_clock_rr','actual_clock_endpoint_normalization',
              'actual_signed_length_error'):
        if k in base:
            values=[np.asarray(x[k],dtype=np.longdouble) for x in (plus,minus,base)]
            out[k]=dict(center=peak(values[2]),symmetric_change=peak((values[0]-values[1])/2),
                        midpoint_defect=peak((values[0]+values[1])/2-values[2]))
            if k=='height_nodes':
                out[k]['directional_discrepancy']=peak((values[0]-values[1])/(2*h)-model['dheight'])
    return err,out


def inspect(parent,stage,j,k):
    model=stage['checks'][j];h=model['literal_checks']['steps'][k]
    v=parent.file(model['direction']);vkey=aid(v)
    pred=parent.file(model['product'])
    truth=pred['product'];minus,plus=[parent.file(n) for n in model['pairs'][k]]
    if not all(a['regular'] for a in (minus,plus)):raise ValueError('irregular natural signed pair')
    actual=(plus['rows']-minus['rows'])/(2*h);orig=ratio(actual,truth)
    ref=model['literal_checks']['all_errors'][k]
    if not np.isclose(orig,ref,rtol=2e-9,atol=2e-13):
        raise ValueError('stored native signed rows do not reproduce the actual original check')
    readers,qid,_active=stage['key'];pid=aid(plus['q']);mid=aid(minus['q'])
    world=readers[0][0]
    if readers[1][0]!=world:raise ValueError('two grids use different worlds')
    base=parent.value(SYNC,world+[qid]);mods=parent.value(DSYNC,[world,qid,vkey])
    cp=parent.value(SYNC,world+[pid]);cm=parent.value(SYNC,world+[mid])
    de,control=clock_difference(cp,cm,base,mods,h)
    records=[];offset=0;channels=[[],[],[]]
    for side,rkey in enumerate(readers):
        w,offset_id,t_id,phi_id,_=rkey
        def field(which):return parent.value(FIELD,[w,t_id,phi_id,offset_id,which])
        F=field(qid);Fm=field(mid);Fp=field(pid)
        observed=parent.value(OBS,rkey+[qid]);mesh=parent.value(MESH,rkey+[qid])['mesh']
        t,phi=(np.asarray(mesh[s]) for s in ('material_t','material_phi'))
        if aid(t)!=t_id or aid(phi)!=phi_id:raise ValueError('wrong native material labels')
        lattice=SimpleNamespace(t=t,phi=phi)
        def sec(a,b):
            return np.asarray((a.astype(np.longdouble)-b.astype(np.longdouble))/(2*np.longdouble(h)),dtype=float)
        fsec=sec(Fp['physical'],Fm['physical'])
        lm=sec(Fp['m'],Fm['m'])/F['m'];ld=sec(Fp['D'],Fm['D'])/F['D']
        diff=at(base['control_t'],de,t[:,None],phi[None,:])
        # Two new geometric directional push-forwards, side by side. Each uses the original
        # center and indices. The first uses physical secants. The second subtracts only the
        # measured synchronization-control secant error using its own linear synthesis.
        change=(np.stack((fsec,fsec-diff),axis=-1),np.stack((lm,lm),axis=-1),np.stack((ld,ld),axis=-1))
        center,A,_=physical_rows(lattice,F['physical'],F['m'],F['D'],observed['selected'],change)
        L=len(center);sl=slice(offset,offset+L);offset+=L
        if not np.array_equal(center,observed['rows']) and not np.allclose(center,observed['rows'],atol=1e-12,rtol=2e-14):
            raise ValueError('different complete rows for the retained center')
        nlin=actual[sl]-A[:,0];syn=A[:,0]-A[:,1];other=A[:,1]-truth[sl]
        fields=[]
        for name,s,grid in blocks(len(t),len(phi),observed['selected'],L):
            defect=actual[sl][s]-truth[sl][s]
            p=peak(defect)
            if grid:
                ir,ia=divmod(p['index'][0],len(phi));p['t']=float(t[ir]);p['phi']=float(phi[ia])
            fields.append(dict(name=name,original=peak(truth[sl][s]),physical_secant=peak(actual[sl][s]),
                total_error=p,outer_nonlinearity_l2=norm(nlin[s]),synchronization_l2=norm(syn[s]),
                remaining_l2=norm(other[s])))
        records.append(dict(grid=side,blocks=fields,
              represented_world_control_secant_error_by_jet=[peak(v) for v in diff],
              native_area_norms=[norm(z) for z in (nlin,syn,other)],
              signed_units=list(model['pairs'][k]),q_plus=pid,q_minus=mid))
        for a,x in zip(channels,(nlin,syn,other)):a.append(x)
    if offset!=len(actual):raise ValueError('unaccounted original physical rows')
    pieces=[np.concatenate(x) for x in channels];delta=actual-truth
    return dict(stage=stage['stage'],seed=model['seed'],step=h,old_check=ref,native_check=orig,
        baseline_norm=norm(truth),native_secant_norm=norm(actual),column_vs_summed=ratio(truth,pred['direct']),
        discrepancy_l2=norm(delta),components_l2=[norm(x) for x in pieces],
        component_pair_products=[[float(a@b) for b in pieces] for a in pieces],
        exact_decomposition_roundoff=norm(delta-sum(pieces)),control=control,grids=records)
