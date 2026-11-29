"""Directed proofs for one specified work spline, with a complete persisted partition of the moving annulus."""
from fractions import Fraction as Q
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,PI
from r912_displaced_circular_meridian_and_folded_sheet import DRIFT,END as SOURCE_BINARY_END
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT as OLD,labels as old_labels
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import T,END,DELAY
from r932_verified_retained_tensor_velocity_between_material_nodes import canonical_knots,tensor_boards
from r932_verify_the_whole_time_Lie_bound_and_actual_short_orbit import full_cell,ray_test
from r932_released_two_hard_ports_and_whole_geometry import IDENT,parameters


def field_nodes(book,reader,q,source_level=None):
    if source_level is not None:
        labs=old_labels(*source_level['modes']);order,count=source_level['work']
        oldq=np.zeros(len(labs));key=[OLD,list(map(list,labs)),aid(oldq),order,count,0]  # enumerate in the original R925 work reader stored the JSON integer 0
        obs=book.retained('R925_complete_solved_killing_field_and_same_cap_cauchy_observation',key)
        def value(patch,t,p):
            return book.retained('R925_full_physical_source_six_at_exact_quadrature_labels',[OLD,patch,aid(t),aid(p)])
        label=[];shape=[];ports=None
    else:
        if reader.independent:raise ValueError('the canonical velocity uses the registered work reconstruction')
        key=reader.key(q);obs=reader.evaluation(q)
        def value(patch,t,p):return reader.physical(q,np.zeros_like(q),t,p,patch)[0]
        label=list(map(list,reader.labels[3:]));shape=q[3:].tolist()
        ports=[str(Q.from_float(float(x.value))) for x in parameters(q[:3],np.zeros(3))]
    def make():
        angles=np.asarray(obs['angles']);rows=[];times=[];seam=0.;join=None
        for patch in ('bridge','return'):
            ids=[j for j,(name,t) in enumerate(obs['coordinates']) if name==patch]
            t=np.asarray([obs['coordinates'][j][1] for j in ids])
            Y=value(patch,t[:,None],angles[None,:]);U,P=Y[...,1,:],Y[...,2,:]
            L=np.linalg.norm(U,axis=-1);mu=np.linalg.norm(np.cross(U,P),axis=-1)
            if not np.isfinite(mu).all() or min(mu.min(),L.min())<=0:raise ValueError('singular nodal metric')
            w=obs['radial'][ids];phidot=w[...,1]*L/mu
            udot=(w[...,0]-np.sum(U*P,axis=-1)/L*phidot)/L
            z=np.stack([udot,phidot-1.],axis=-1)
            seam=max(seam,float(np.max(abs(z[:,-1]-z[:,0]))));z[:,-1]=z[:,0]
            a=1 if rows else 0
            if a:join=float(np.max(abs(rows[-1]-z[0])))
            rows.extend(z[a:]);times.extend(t[a:])
        # Each raw binary breakpoint comes from the original producer's two separate float
        # multiplications. Its mathematical coordinate comes from the registered piecewise polynomial.
        cuts={0.:Q(0),float(DELAY):DELAY,.15:Q(3,20),.80:Q(4,5),1.:Q(1)}
        for row in DRIFT:
            x=row[1];cuts[float(DELAY)+(1-float(DELAY))*x]=DELAY+(1-DELAY)*Q(x)
        anchors={float(T)*x:T*y for x,y in cuts.items()};anchors[SOURCE_BINARY_END]=END
        knots=canonical_knots(times,sorted(anchors.items()))
        if not all(a<b for a,b in zip(knots[:-1],knots[1:],strict=True)):raise ValueError('wrong winding of radial knots')
        if not np.array_equal(angles[1:-1],(2*np.pi*np.arange(len(angles))/ (len(angles)-1))[1:-1]):
            raise ValueError('a nonuniform angular sample requires its own exact coordinate identity')
        return dict(knots=list(map(str,knots)),turns=[str(Q(j,len(angles)-1)) for j in range(len(angles))],
            raw_radial=np.asarray(times),raw_radians=angles,values=np.asarray(rows),angular_seam_debit=seam,
            radial_seam_debit=join,labels=label,shape=shape,ports=ports,source=key)
    return book.unit('R932_actual_nodal_components_for_one_registered_continuous_work_velocity',key,make)


def coefficient_table(book,nodes,factor):
    key=[nodes['source'],aid(nodes['values']),nodes['knots'],nodes['turns'],str(factor)]
    def make():
        us=list(map(Q,nodes['knots']));ps=list(map(Q,nodes['turns']))
        table=tensor_boards(us,ps,nodes['values'])
        # Store the directed dyadic numerators compactly as decimal strings, including zeros.
        out=[]
        scale=interval(factor)
        for row in table:
            cells=[]
            for cell in row:
                controls=[]
                for strip in cell:
                    pairs=[]
                    for pair in strip:
                        vals=[scale*v for v in pair]
                        pairs.append([[str(v.lo),str(v.hi)] for v in vals])
                    controls.append(pairs)
                cells.append(controls)
            out.append(cells)
        return dict(boards=out,provenance=key,unwindowed_components='u_velocity, angular_velocity_minus_one')
    return book.unit('R932_certified_periodic_not_a_knot_tensor_cubic_from_retained_nodal_values',key,make)


def real_cube(table,i,j):
    return [[[I(Q(a),Q(b)) for a,b in pair] for pair in row] for row in table['boards'][i][j]]


def children(box):
    a,b,c,d=box;x=(a+b)/2;y=(c+d)/2
    return [(a,x,c,y),(a,x,y,d),(x,b,c,y),(x,b,y,d)]


def enclosure(book,nodes,table,i,j,box,mode):
    us=list(map(Q,nodes['knots']));ps=list(map(Q,nodes['turns']));cell=(us[i],us[i+1],ps[j],ps[j+1])
    key=[table['provenance'],i,j,list(map(str,box)),mode]
    def calc():
        cube=real_cube(table,i,j)
        data=(nodes['labels'],nodes['shape'],nodes['ports'])
        try:
            if mode=='full':return full_cell(cube,cell,box,*data)
            u=(box[0]+box[1])/2;p=(box[2]+box[3])/2
            observations=[]
            for beta in (Q(1,4096),Q(1,65536),Q(1,1048576)):
                for ray in ((1,0),(0,1),(1,1)):
                    value=ray_test(cube,cell,(u,p),ray,beta,*data)
                    observations.append(value)
                    if value.get('any_one_fixed_target_strict_failure'):return dict(rays=observations,strict=True)
            return dict(rays=observations,strict=False)
        except ArithmeticError as exc:return dict(unresolved=str(exc))
    return book.unit('R932_one_entire_material_cell_or_one_certified_time_tube',key,calc)


def audit(book,nodes,table,state,save,quota,maxdepth):
    us=list(map(Q,nodes['knots']));ps=list(map(Q,nodes['turns']))
    if not state:
        tasks=[(i,j,[str(x) for x in (u,v,p,r)],0) for i,(u,v) in enumerate(zip(us[:-1],us[1:],strict=True))
               for j,(p,r) in enumerate(zip(ps[:-1],ps[1:],strict=True))]
        # Look for a signed time witness first on the actual middle of the moving section.
        chosen=sorted(tasks,key=lambda z:abs(Q(z[2][0])+Q(z[2][1])-Q(3,4))+abs(Q(z[2][2])+Q(z[2][3])-Q(1,4)))[:4]
        state.update(source=table['provenance'],rays=chosen,pending=tasks,unresolved=[],covered=[],strict=None)
        save()
    if state['source']!=table['provenance']:raise ValueError('different work flow on restart')
    while quota and state['rays'] and not state['strict']:
        i,j,b,d=state['rays'][0]
        v=enclosure(book,nodes,table,i,j,tuple(map(Q,b)),'ray')
        if v.get('strict'):state['strict']=dict(i=i,j=j,box=b,measurement=v)
        state['rays'].pop(0);quota-=1;save()
    while quota and state['pending'] and not state['strict']:
        i,j,b,d=state['pending'][0];box=tuple(map(Q,b))
        v=enclosure(book,nodes,table,i,j,box,'full')
        good=(v.get('relative_gram_for_all_times') and v.get('curvature_certificate') and v.get('length_comparison_certificate'))
        state['pending'].pop(0)
        if good:state['covered'].append([i,j,b,v])
        elif d==maxdepth:state['unresolved'].append([i,j,b,v])
        else:state['pending'].extend([i,j,list(map(str,z)),d+1] for z in children(box))
        quota-=1;save()
    area=sum((Q(b[1])-Q(b[0]))*(Q(b[3])-Q(b[2])) for i,j,b,v in state['covered'])
    state['covered_parameter_area']=str(area)
    state['whole_all_time_gram_and_curvature']=bool(not state['pending'] and not state['unresolved'] and area==END)
    state['strict_result_applies_to_only_one_registered_world_and_work_flow']=bool(state['strict'])
    save()
