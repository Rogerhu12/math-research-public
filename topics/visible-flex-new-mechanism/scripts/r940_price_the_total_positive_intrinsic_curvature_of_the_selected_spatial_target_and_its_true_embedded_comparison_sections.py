"""Measure the positive-curvature budget of one fixed material tensor, with embedded sections as independent controls."""
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from affine_conformal_rows import Basis,SH,DEN,mix,rational_jets,time_row,points
from selected_embedded_reference import load_world
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from actual_joint_fixed_product_torus_world import fixed_front_at
from one_embedded_registered_section_as_reference import ordered_shear
from positive_registered_final_world import layer
from spatially_weighted_true_section_reference import GRID,NEW,SECTIONS,Tensor,WEIGHT,prepare_jets
from constant_area_parallel_repair import report

def digest(x):return hashlib.sha256(x.astype('<i8').tobytes()).hexdigest()

class StaticSection:
    def __init__(self,K,ts,j,g,A,P=None):
        self.g=g;self.t=ts[j];self.raw=K[j]/DEN;self.layers=[]
        for nodes,cs in g['extra']:
            k,v=time_row(nodes,self.t)
            self.layers.append((True,np.tensordot(v,cs[k:k+2],axes=1)/g['chart_den']))
        for c in g['chart']['layers']:
            self.layers.append((False,mix(g['chart']['nodes'],self.t,c)/g['chart']['denominator']))
        C=g['c'];self.layers.append((False,mix(C['time'],self.t,C['chart'][g['ix']])/int(C['chart_denominator'])))
        self.shift=mix(g['f']['shift_time'],self.t,g['f']['registered_shift'])
        maps=g['maps'];k,z=time_row(maps['knots'],self.t);self.b=z@(maps['centers'][k:k+2]/int(maps['denominator']))
        self.target=None if P is None else np.linalg.cholesky(P)
        Y=rational_jets(A.jets(self.raw),self.b)
        if self.target is not None:Y=Y@self.target
        self.scale=np.sqrt(g['astar']/np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1).mean())
    def at(self,q):
        z=q.copy();J=np.repeat(np.eye(2)[None],len(q),axis=0);U=np.zeros((len(q),2,2,2))
        for masked,c in self.layers:
            if masked:layer(z,J,U,c,self.g['locks'],self.t)
            else:ordered_shear(z,J,U,c)
        X=rational_jets(Basis(z+self.shift,*SH,2).jets(self.raw),self.b)
        if self.target is not None:X=X@self.target
        X*=self.scale;T=J@X[:,1:3]
        D=np.einsum('pia,pabk,pjb->pijk',J,X[:,[3,4,4,5]].reshape(-1,2,2,3),J)+np.einsum('pija,pak->pijk',U,X[:,1:3])
        return np.concatenate((T,D[:,0,0,None],D[:,0,1,None],D[:,1,1,None]),axis=1)

def direct(J):
    N=np.cross(J[:,0],J[:,1]);rho=np.linalg.norm(N,axis=1)
    II=np.einsum('pi,pji->pj',N/rho[:,None],J[:,2:])
    return (II[:,0]*II[:,2]-II[:,1]**2)/rho

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,g,_=load_world();parent,_,_,_,_=accepted();(K,_,_,proof),identity,_=load_actual()
    chart=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    z=np.load(p/'spatially_varying_nonnegative_section_controls_on_the_actual_joint_torus.npz')
    if tuple(z['grid'])!=GRID or digest(parent)!=str(z['old_physical_sha']) or digest(K)!=str(z['physical_sha']) or digest(chart)!=str(z['prior_chart_sha']):
        raise ArithmeticError('weights and world identity mismatch')
    ref=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    M=ref['physical_tensor']/int(ref['denominator'])
    w=z['weights']/int(z['weight_denominator']);c=z['density']/int(z['density_denominator'])
    w0=np.repeat(np.r_[z['initial_weights']/WEIGHT,np.zeros(len(NEW))][:,None],w.shape[1],axis=1)
    A=Basis(points((101,113),.321),*SH,1)
    parts=[StaticSection(seed,ts,144,g,A,M)]
    parts.extend(StaticSection(parent,ts,j,g,A) for j in SECTIONS)
    parts.extend(StaticSection(K,ts,j,fixed_front_at(g,ts[j],ts,chart),A) for j in NEW)
    test=points((5,7),.173);a=prepare_jets(seed,parent,K,ts,g,chart,M,A,test)
    err=max(abs(st.at(test)-J).max() for st,J in zip(parts,a))
    if err>2e-10:raise ArithmeticError(('registered second-jet reconstruction',err))
    names=['selected variable target','constant control initialization','embedded affine 144','moving half 0','moving half 140','moving half 192','moving half 292']
    rec=[]
    for shape,shift in [((43,49),.243),((83,97),.431),((149,173),.723),((247,283),.351),((337,389),.657)]:
        q=points(shape,shift);acc=np.zeros((len(names),3))
        for tail in np.array_split(q,(len(q)+999)//1000):
            J=[st.at(tail) for st in parts]
            T=Tensor(J,tail,c);v=[]
            for C in (w,w0):
                raw=T.state(C);kc,GG=T.curvature(raw,1.,np.arange(len(tail)))
                rho=T.ef*np.sqrt(np.linalg.det(GG))
                v.append(kc*rho)
            v.extend(direct(J[i]) for i in [0,*range(len(J)-len(NEW),len(J))])
            for i,d in enumerate(v):
                acc[i]+=np.array([np.sum(np.maximum(d,0.)),np.sum(np.maximum(-d,0.)),np.sum(d)])
        acc/=len(q);rec.append(dict(mesh=shape,offset=shift,positive_negative_signed=acc.tolist()))
        print('true global positive curvature integral versus 4pi',shape,acc.tolist(),flush=True)
    report(o,'the_actual_positive_curvature_integrals_of_two_static_target_metrics_and_five_registered_embedded_sections.json',
        dict(registered_jets_error=err,world=digest(K),fixed_weights=digest(z['weights']),threshold=4*np.pi,fields=names,quadratures=rec,
        scope='independent converging quadratures only; a negative surplus needs a directed upper enclosure before exclusion'))
if __name__=='__main__':main()
