"""Continue the 24 retained interior fields and place new joint directions at the actual three extrema."""
import numpy as np
from scipy.optimize import linprog
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import chart
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import insert
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
from r938_interior_cartesian_tangent_corrections_for_the_global_translating_sphere_strain import install

def newest(rows,count):
    functions=[lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1]]
    ordered=[sorted([r for r in rows if 0<r['time']<1],key=f,reverse=True) for f in functions]
    labs=[];points=[]
    for wave in zip(*ordered,strict=True):
        for kind,r in enumerate(wave):
            keys=([r['gram_peak'][0]],[r['curvature'][1]],r['balls'][1:3],[r['minimum'][0]])[kind]
            for label in keys:
                p=chart([label])[0,0]
                if all(np.linalg.norm(p-z)>.024 for z in points):
                    labs.append(tuple(label));points.append(p)
                if len(labs)>=count:return labs
    return labs

def physical_columns(mesh,donor,child,extra,radius):
    original=install(mesh,donor,child['new_spatial_centers'],child['new_spatial_radius'])
    middle=mesh.nvar
    insert(mesh,extra,radius)
    return original,middle

def integrated_columns(meshes,donor,child,extra,radius):
    labs=set()
    for m in meshes:
        m.attach_contacts()
        for tab in m.short.tables:labs.update(tab.labels)
    if labs:
        comp=FourMobile(2,labs,donor['original_centers'],donor['new_centers'],donor['peak_centers'],[],independent=False)
        physical_columns(comp,donor,child,extra,radius)
        if any(comp.nvar!=m.nvar for m in meshes):raise ValueError('different short-segment material or columns')
        for m in meshes:m.short.attach(comp)
    return len(labs)

def joint(rows,shape,trust,count,visit,peaks):
    strength=np.zeros((3,*shape[:2]))
    for w,k,y,J in rows:
        if y>.65*peaks[k]:
            strength[k]+=w[:,None]*np.linalg.norm(J,axis=1)[None]/max(peaks[k],1.e-8)*(y/peaks[k])**4
    names=[]
    for a in strength:
        rank=np.argsort(-a.ravel(),kind='stable');names.extend(rank[a.ravel()[rank]>0.][:count//3])
    combined=np.sum(strength/np.maximum(np.max(strength,axis=(1,2),keepdims=True),1.e-12),axis=0)
    rank=np.argsort(-combined.ravel(),kind='stable')
    names.extend(rank[combined.ravel()[rank]>0.][:count])
    names=np.asarray(list(dict.fromkeys(names))[:count],dtype=int)
    if not len(names):raise ArithmeticError('all measured physical directions vanish')
    it,ix=np.unravel_index(names,shape[:2]);n=3*len(names)
    G=[];b=[]
    for w,k,y,J in rows:
        if y<.5*peaks[k]:continue
        g=np.zeros(n+3);g[:n]=(w[it,None]*J[ix]).ravel()/peaks[k];g[n+k]=-1.
        G.append(g);b.append(-y/peaks[k])
    G=np.asarray(G);sc=np.maximum(1.,np.max(abs(G[:,:n]),axis=0));G[:,:n]/=sc
    # Positive/negative split prevents a zero-gradient column from taking a trust-box endpoint.
    A=np.column_stack((G[:,:n],-G[:,:n],G[:,n:]))
    objective=np.array(((1.,.34,.36),(.8,.7,.5),(.9,.4,.8))[visit%3])
    sol=linprog(np.r_[np.full(2*n,.00025),objective],A_ub=A,b_ub=np.asarray(b),
                bounds=[(0.,trust)]*(2*n)+[(0.,1.003)]*3,method='highs')
    info=dict(success=bool(sol.success),status=int(sol.status),message=sol.message,pairs=names.tolist(),rows=len(b))
    if not sol.success:return None,info
    delta=np.zeros(shape);delta[it,ix]=((sol.x[:n]-sol.x[n:2*n])/sc).reshape(-1,3)
    return delta,dict(info,predicted=(sol.x[-3:]*peaks).tolist())
