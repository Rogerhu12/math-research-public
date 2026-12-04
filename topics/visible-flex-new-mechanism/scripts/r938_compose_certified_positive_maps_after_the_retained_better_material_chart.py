"""Positive forward maps composed after the retained better material chart.
The complete spatial world and reference metric are unchanged when the outer
map is reset to identity after its accepted coefficients enter the base chain.
"""
import json
import numpy as np
from r938_guard_the_complete_two_label_chart_on_every_radial_bernstein_and_angular_cell import CellLabels
from r938_put_new_material_labels_after_the_exact_inverse_of_the_three_retained_positive_clocks import basis_at_pairs,NaturalJointObjective
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Reference

SPEC=('label_radial_controls','label_angular_modes','hard_coordinate_width',
      'radial_guard_subdivisions','angular_guard_cells','minimum_label_radial_derivative',
      'minimum_label_angular_derivative','minimum_label_determinant')

def layer_record(D,c,guard):
    return dict(coefficients=D.copy(),configuration={k:c[k] for k in SPEC},
        determinant_lower=float(guard['determinant_lower']))

def layer_on_six(S,layer):
    c=layer['configuration'];B,unused=basis_at_pairs(S,c['label_radial_controls'],
        c['label_angular_modes'],c['hard_coordinate_width'])
    return S+(B.reshape(6*len(S[0]),-1)@layer['coefficients'].reshape(-1,2)).reshape(S.shape)

def identity_pairs(q,u):
    q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));q=q.ravel();u=u.ravel()
    S=np.zeros((6,len(q),2));S[0,:,0]=q;S[0,:,1]=u;S[1,:,0]=1;S[2,:,1]=1
    return S

def chain_at_pairs(q,u,layers):
    S=identity_pairs(q,u)
    for layer in layers:S=layer_on_six(S,layer)
    return S

def load_material_layers(old):
    if 'material_base_layer_count' in old:
        layers=[]
        for i in range(int(old['material_base_layer_count'])):
            p='material_layer_'+str(i)+'_'
            layers.append(dict(coefficients=old[p+'coefficients'].copy(),
                configuration=json.loads(str(old[p+'configuration'])),
                determinant_lower=float(old[p+'determinant_lower'])))
    else:layers=[]
    c=json.loads(str(old['configuration']))
    plain=CellLabels(np.array([0.,.5,1.]),np.array([0.,1.,3.]),c)
    g=plain.guard(old['label_coefficients'])
    if g['determinant_lower']<=0:raise ArithmeticError('The retained forward map has no positive whole-cell bound')
    layers.append(layer_record(old['label_coefficients'],c,g))
    return layers

def layer_arrays(layers):
    data={'material_base_layer_count':np.array(len(layers))}
    for i,layer in enumerate(layers):
        p='material_layer_'+str(i)+'_'
        data[p+'coefficients']=layer['coefficients']
        data[p+'configuration']=np.array(json.dumps(layer['configuration'],sort_keys=True))
        data[p+'determinant_lower']=np.array(layer['determinant_lower'])
    return data

class ComposedLabels(CellLabels):
    def __init__(self,q,u,c,layers,cache):
        super().__init__(q,u,c);self.layers=layers
        key=(tuple(q),tuple(u))
        if key not in cache:
            qq,uu=np.meshgrid(q,u,indexing='ij')
            cache[key]=chain_at_pairs(qq.ravel(),uu.ravel(),layers)
        self.S=cache[key]
        self.B,knots=basis_at_pairs(self.S,self.nr,c['label_angular_modes'],c['hard_coordinate_width'])
        if not np.array_equal(knots,self.knots):raise ArithmeticError('Material basis and its positive whole-cell guard differ')
        self.base_determinant_lower=float(np.prod([x['determinant_lower'] for x in layers]))
        dq=np.empty(len(q));dq[0]=(q[1]-q[0])/2;dq[-1]=(q[-1]-q[-2])/2
        dq[1:-1]=(q[2:]-q[:-2])/2
        jac=np.linalg.det(self.S[1:3].transpose(1,0,2))
        weights=np.repeat(dq,len(u))*jac
        if weights.min()<=0:raise ArithmeticError('The retained material coordinate integration lost positivity')
        self.integration_weights=weights/weights.sum()
        self.local_weights=np.sqrt(self.n*self.integration_weights)
    def values(self,D):
        return (self.B.reshape(6*self.n,-1)@D.reshape(-1,2)).reshape(6,self.n,2)
    def adjoint(self,A):
        return (self.B.reshape(6*self.n,-1).T@A.reshape(6*self.n,2)).reshape(self.nr,self.na,2)
    def evaluate(self,D):return self.S+self.values(D)
    def guard(self,D):
        out=super().guard(D)
        if hasattr(self,'base_determinant_lower'):
            out.update(guard_kind='positive_outer_forward_map_composed_with_retained_positive_material_maps',
                determinant_lower_applies_to='current outer T',
                base_material_map_count=len(self.layers),
                base_composition_determinant_lower=self.base_determinant_lower,
                complete_composition_determinant_lower=out['determinant_lower']*self.base_determinant_lower)
        return out

class MaterialJointObjective(NaturalJointObjective):
    def summary(self,x):
        out=super().summary(x)
        out['retained_base_material_at_most_compressed_point']=out.pop('original_material_at_most_compressed_point')
        return out

def equilibrated_scales(J,baseline,c,stage):
    rng=np.random.default_rng(c['gradient_seed']+700+stage)
    diagonal=np.zeros(J.shape[1])
    for unused in range(c['column_equilibration_probes']):
        v=2*rng.integers(0,2,size=J.shape[0])-1
        z=J.rmatvec(v.astype(float));diagonal+=z*z
    diagonal/=c['column_equilibration_probes']
    scales=1/np.sqrt(diagonal+c['column_equilibration_floor'])
    scales=np.clip(scales,baseline*c['column_scale_ratio'][0],baseline*c['column_scale_ratio'][1])
    return scales,dict(probes=c['column_equilibration_probes'],
        estimated_column_norm_range=[float(np.sqrt(diagonal.min())),float(np.sqrt(diagonal.max()))],
        variable_scale_range=[float(scales.min()),float(scales.max())],
        changes_the_linear_solver_only=True)
