"""Evaluate the time-continuous fixed-cap world after the saved curvature patches in either complete material atlas."""
from pathlib import Path
import json
import numpy as np
import r939_restore_the_full_cap_fixed_midpoint_motion_on_the_moving_spindle_disk_and_the_original_registered_material_atlas as earlier
import r939_bend_separate_high_curvature_points_of_the_actual_spindle_by_cap_fixed_normal_quadratics_in_their_measured_principal_directions as local
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material


def blend(nodes,coeff,t):
    i=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    a=np.clip((t-nodes[i])/(nodes[i+1]-nodes[i]),0.,1.);a=a**3*(10+a*(-15+6*a))
    return (1-a)*coeff[i]+a*coeff[i+1]


class Movie:
    def __init__(self,cfg,folder):
        self.parent=earlier.Movie(cfg,folder);self.initial=self.parent.initial;self.groups=[]
        for name in cfg.get('accepted_guarded',[]):
            with np.load(Path(folder)/name) as z:self.groups.append({k:z[k].copy() for k in z})
        self.registration=None
        if cfg.get('outer_material_family'):
            with np.load(Path(folder)/cfg['outer_material_family']) as z:
                self.registration={k:z[k].copy() for k in ('times','coeff','knots','angular','entry_bound')}
            if np.any(self.registration['coeff'][0]):raise ValueError('The new atlas alters the fixed initial metric')
    def cap(self,t):return earlier.profile(self.parent.parent,t)
    def additions(self,t):
        cap=self.cap(t);actions=[]
        for rec in self.groups:
            op=json.loads(str(rec['op_json'].item()));lo,hi=op['time_activation'];w=np.clip((t-lo)/(hi-lo),0.,1.);w=w**3*(10+w*(-15+6*w))
            if w==0:continue
            i=int(rec['iteration']);theta=float(rec['theta'])
            ss=[earlier.mid.Flow(theta,(-1)**i*.32,cap,op),earlier.mid.Flow(theta+1.27,(-1)**i*.77,cap,dict(op,lower=op['second_lower']))]
            for s,n in zip(ss,rec['steps']):s.steps=int(n)
            ss.extend(local.Local(*args,cap,op) for args in zip(rec['centers'],rec['normals'],rec['tangents'],rec['radii']))
            chunks=np.split(w*rec['coeff'],np.cumsum([s.size for s in ss])[:-1])
            actions.extend(zip(ss,chunks))
            actions.extend((earlier.base.area.Axis(j,cap,op),np.array([w*float(rec['area_correction'])])) for j in (0,1))
        return actions
    def after_joint(self,t):
        return self.parent.parent.actions(t)+self.parent.actions(t)+self.additions(t)
    def evaluate_native(self,t,x,u):
        Y=self.parent.eval(t,x,u,True);actions=self.additions(t)
        if actions:
            F=earlier.mid.old.compose(Y,actions);F.update(frame=F['T'],I=F['G'],q=Y['q'],angle=Y['angle'],J=Y['J']);return F
        # The retained source exposes frame/I in time intervals where no preceding physical map is active.
        T=Y['frame'];G=T@T.transpose(0,2,1);II=-np.einsum('ni,nabi->nab',Y['N'],Y['acc'])
        L=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
        Y=dict(Y,T=T,G=G,II=II,K=K,I=G);return Y
    def eval(self,t,x,u,second=True):
        layer=[];r=self.registration
        if r is not None:
            for c in blend(r['times'],r['coeff'],t):
                if np.any(c):
                    v=material.Layer(r['knots'],int(r['angular']),float(r['entry_bound']));v.c[:]=c;layer.append(v)
        if not layer:Y=self.evaluate_native(t,x,u)
        else:
            source={}
            class Source:
                def eval(inner,q,a):
                    source['F']=self.evaluate_native(t,q,a);return source['F']
            q=material.compose(Source(),layer,np.asarray(x),np.asarray(u));F=source['F']
            T=q['T'];G=T@T.transpose(0,2,1);N=F['N'];II=-np.einsum('ni,nabi->nab',N,q['acc'])
            L=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
            Y=dict(X=q['X'],T=T,G=G,acc=q['acc'],N=N,II=II,K=K,frame=T,I=G,q=F['q'],angle=F['angle'],J=q['J']@F['J'])
        if not second:Y.pop('acc',None)
        return Y
    def hard(self,t):
        X,N=self.parent.hard(t);actions=self.additions(t)
        if not actions:return X,N
        Y=earlier.mid.old.compose(earlier.base.prior.hard_frame(X,N),actions)
        return Y['X'],Y['N']
